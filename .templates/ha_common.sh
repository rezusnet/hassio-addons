#!/bin/bash
# shellcheck shell=bash
# ha_common.sh -- the Home Assistant runtime integration module.
#
# Owns what an add-on needs from the Supervisor at runtime: option -> env
# export (scalar options and env_vars, !secret resolution, s6 container
# environment, /.env, /etc/environment, /run/ha.env), timezone, secret
# generation/persistence and required-option checks. Sourced by
# ha_entrypoint.sh (which runs ha::export_options before cont-init and loads
# /run/ha.env for later scripts and services) and by every 99-run.sh.

# --- helpers ---------------------------------------------------------------

# Quote a value for inclusion in shell code (single quotes).
ha::shell_quote() {
    local s="$1"
    s="${s//\'/\'\"\'\"\'}"
    printf "'%s'" "$s"
}

# Quote a value for dotenv-style files (double quotes + minimal escaping).
ha::dotenv_quote() {
    local v="$1"
    v="${v//\\/\\\\}"
    v="${v//\"/\\\"}"
    v="${v//$'\n'/\\n}"
    v="${v//$'\r'/\\r}"
    printf '"%s"' "$v"
}

# Resolve a `!secret <name>` reference against the HA secrets file.
ha::resolve_secret() {
    local value="$1" name line
    local secrets_file=""
    [ -f /homeassistant/secrets.yaml ] && secrets_file="/homeassistant/secrets.yaml"
    [ -z "${secrets_file}" ] && [ -f /config/secrets.yaml ] && secrets_file="/config/secrets.yaml"

    if [[ ! "${value}" =~ ^[[:space:]]*\!secret[[:space:]]+(.+)$ ]]; then
        printf '%s' "${value}"
        return 0
    fi
    name="${BASH_REMATCH[1]}"
    if [ -z "${secrets_file}" ]; then
        bashio::log.warning "ha_common: secrets file not mounted; cannot resolve !secret ${name}"
        printf '%s' "${value}"
        return 0
    fi
    line="$(
        awk -v k="${name}" '
            /^[[:space:]]*#/ {next}
            $0 ~ "^[[:space:]]*" k ":[[:space:]]*" {
                sub("^[[:space:]]*" k ":[[:space:]]*", "", $0)
                print
                exit
            }
        ' "${secrets_file}"
    )"
    if [ -z "${line}" ]; then
        bashio::log.warning "ha_common: secret '${name}' not found in ${secrets_file}"
        printf '%s' "${value}"
        return 0
    fi
    printf '%s' "${line}"
}

# --- public interface ------------------------------------------------------

# ha::load_env -- load the environment written by ha::export_options.
ha::load_env() {
    if [ -f /run/ha.env ]; then
        # shellcheck disable=SC1091
        . /run/ha.env
    fi
}

# ha::option ENV_NAME OPTION_NAME [--bool1]
# Export one manifest option under ENV_NAME (empty when unset). --bool1 maps
# bashio booleans to 1/0.
ha::option() {
    local env_name="$1" option="$2" mode="${3:-}" value=""
    if bashio::config.has_value "${option}"; then
        value="$(bashio::config "${option}")"
    fi
    if [ "${mode}" = "--bool1" ]; then
        if bashio::config.true "${option}"; then value="1"; else value="0"; fi
    fi
    export "${env_name}=${value}"
}

# ha::require OPTION_NAME "message"
# Abort startup when a required option is unset.
ha::require() {
    local option="$1" message="$2"
    if ! bashio::config.has_value "${option}"; then
        bashio::exit.nok "${message}"
    fi
}

# ha::apply_tz -- export the TZ option and point /etc/localtime at it.
ha::apply_tz() {
    if ! bashio::config.has_value 'TZ'; then
        return 0
    fi
    local tz
    tz="$(bashio::config 'TZ')"
    export TZ="${tz}"
    if [ -f "/usr/share/zoneinfo/${tz}" ]; then
        ln -snf "/usr/share/zoneinfo/${tz}" /etc/localtime 2> /dev/null || true
        echo "${tz}" > /etc/timezone 2> /dev/null || true
    fi
    bashio::log.info "Timezone set to ${TZ}"
}

# ha::env_vars -- apply the `env_vars` option list (TSV pattern; never word-split
# the pretty-printed JSON).
ha::env_vars() {
    local json_source="${HA_OPTIONS_JSON:-/data/options.json}"
    [ -f "${json_source}" ] || return 0
    command -v jq > /dev/null 2>&1 || return 0
    local var_name var_value
    while IFS=$'\t' read -r var_name var_value; do
        [ -z "${var_name}" ] && continue
        export "${var_name}=${var_value}"
        bashio::log.info "Set env var: ${var_name}"
    done < <(jq -r '(.env_vars // []) | .[] | [(.name // ""), (.value // "")] | @tsv' "${json_source}")
}

# ha::secret ENV_NAME OPTION_NAME [--length BYTES] [--min CHARS] [--file PATH]
# Resolve a secret: option value > persisted file > freshly generated and
# persisted. Exports ENV_NAME.
ha::secret() {
    local env_name="$1" option="$2"
    shift 2
    local length=32 min_length=16 secret_file="/data/secrets/${env_name}"
    local value=""
    while [ $# -gt 0 ]; do
        case "$1" in
            --length)
                length="$2"
                shift 2
                ;;
            --min)
                min_length="$2"
                shift 2
                ;;
            --file)
                secret_file="$2"
                shift 2
                ;;
            *)
                shift
                ;;
        esac
    done

    if bashio::config.has_value "${option}"; then
        value="$(bashio::config "${option}")"
        bashio::log.info "Using configured ${option}"
    elif [ -f "${secret_file}" ]; then
        value="$(cat "${secret_file}")"
        bashio::log.info "Using persisted ${env_name}"
    else
        mkdir -p "$(dirname "${secret_file}")"
        value="$(openssl rand -hex "${length}")"
        printf '%s' "${value}" > "${secret_file}"
        chmod 600 "${secret_file}"
        bashio::log.warning "Generated a fresh ${env_name}; persisted in ${secret_file}. Set ${option} explicitly for a stable value."
    fi

    if [ "${#value}" -lt "${min_length}" ]; then
        bashio::exit.nok "${env_name} must be at least ${min_length} characters (current: ${#value})."
    fi
    export "${env_name}=${value}"
}

# ha::export_options -- export scalar manifest options and env_vars entries as
# environment variables and publish them where the add-on processes look:
# the current shell, the s6 container environment, /.env, /etc/environment and
# /run/ha.env (sourced by ha_entrypoint.sh for later cont-init scripts and
# services). No-op outside Supervisor-managed execution.
ha::export_options() {
    if ! bashio::supervisor.ping 2> /dev/null; then
        return 0
    fi

    local json_source="${HA_OPTIONS_JSON:-/data/options.json}"
    if [ ! -f "${json_source}" ] || ! command -v jq > /dev/null 2>&1; then
        bashio::log.warning "ha_common: ${json_source} or jq missing; skipping option export"
        return 0
    fi

    local s6_env_dir=""
    if [ -d /run/s6/container_environment ]; then
        s6_env_dir="/run/s6/container_environment"
    elif [ -d /var/run/s6/container_environment ]; then
        s6_env_dir="/var/run/s6/container_environment"
    fi

    local runtime_env="/run/ha.env"
    local kv_file
    mkdir -p /run /etc
    : > "${runtime_env}"
    kv_file="$(mktemp "${TMPDIR:-/tmp}/ha-env.XXXXXX")"

    local key value
    while IFS= read -r -d $'\0' key && IFS= read -r value; do
        if [[ ! "${key}" =~ ^[A-Za-z_][A-Za-z0-9_]*$ ]]; then
            bashio::log.warning "Skipping invalid env var name: ${key}"
            continue
        fi
        value="$(ha::resolve_secret "${value}")"
        if [[ "${key,,}" =~ pass|token|secret|apikey|api_key|private|pwd|key ]]; then
            bashio::log.blue "${key}=******"
        else
            bashio::log.blue "${key}=${value}"
        fi
        export "${key}=${value}"
        if [ -n "${s6_env_dir}" ]; then
            printf '%s' "${value}" > "${s6_env_dir}/${key}"
        fi
        printf '%s=%s\n' "${key}" "$(ha::dotenv_quote "${value}")" >> "${kv_file}"
        printf 'export %s=%s\n' "${key}" "$(ha::shell_quote "${value}")" >> "${runtime_env}"
    done < <(
        jq -r '
            def emit(k; v): "\((k|tostring))\u0000\((v|tostring))";

            . as $root
            | (
                ($root.env_vars? // [])[] as $e
                | if ($e|type) == "object" then
                      if ($e|has("name") and has("value")) then
                          emit($e.name; ($e.value // ""))
                      else
                          $e|to_entries[]|emit(.key; (.value // ""))
                      end
                  else
                      ($e|tostring) as $s
                      | if ($s|test("^[^=]+=")) then
                            ($s|capture("^(?<k>[^=]+)=(?<v>.*)$")) as $m
                            | emit($m.k; $m.v)
                        else empty end
                  end
              ),
              (
                $root
                | to_entries[]
                | select(.key != "env_vars")
                | select((.value|type) != "object" and (.value|type) != "array" and (.value|type) != "null")
                | emit(.key; .value)
              )
        ' "${json_source}"
    )

    {
        echo "# --- BEGIN ADDON ENV (generated) ---"
        cat "${kv_file}"
        echo "# --- END ADDON ENV (generated) ---"
    } > "/.env.tmp"
    mv "/.env.tmp" "/.env"
    cp "/.env" "/etc/environment"
    rm -f "${kv_file}"

    if [ -n "${TZ:-}" ] && [ -f "/usr/share/zoneinfo/${TZ}" ]; then
        ln -snf "/usr/share/zoneinfo/${TZ}" /etc/localtime 2> /dev/null || true
        echo "${TZ}" > /etc/timezone 2> /dev/null || true
    fi
}
