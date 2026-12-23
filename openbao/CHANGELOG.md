<!-- markdownlint-disable -->
<!-- Changelog entries mirror upstream release notes verbatim; upstream formatting is intentionally preserved, so style rules are disabled for this file. -->

## 2.7.4.4 (2026-12-23)

- Runtime HA integration moved into the shared `ha_common.sh` module (`ha::apply_tz`, `ha::env_vars`, `ha::secret`, `ha::require`, `ha::export_options`; option export is loaded from `/run/ha.env` instead of rewriting scripts); the duplicated per-script blocks were removed.

## 2.7.4.3 (2026-12-23)

- Migrate to the Supervisor 2026.07 app-based mapping names (`app_config` / `all_app_configs` / `local_apps`) and pin `homeassistant: 2026.7.0`.
- Publish `init.json` under `/app_configs/<id>_openbao` (the Supervisor 2026.07 mount path).

## 2.7.4.2 (2026-12-23)

- Build: shared `.templates/` scripts are copied via the named `templates` build context (`COPY --from=templates`) — no image content change.

## 2.7.4.1 (2026-12-21)

- Fix the add-on config folder mapping: `addon_configs:rw` was not a valid mapping type and was silently ignored, so the documented init.json publication never happened. Now mapped via `all_addon_configs:rw`.
- Add `translations/en.yaml` (readable option labels in the Configuration tab).
- Fix broken `org.opencontainers.image.documentation` link (`blob/master`).

## 2.7.4 (2026-12-18)

Updated to upstream OpenBao **2.7.4**:

SECURITY:

* all: Introduce and adopt parameter canonicalization, fixing `allowed_parameters` and `denied_parameters`. GHSA-6746-jjxj-w8mv. [[GH-4742](https://github.com/openbao/openbao/pull/4742)]
* core/identity: Limit sizes of cached authorization requests. GHSA-vpjc-grhc-rqh6. [[GH-4742](https://github.com/openbao/openbao/pull/4742)]
* core/policies: Ensure policy paths canonicalize correctly, forbidding path traversal in policy names. GHSA-6746-jjxj-w8mv. [[GH-4742](https://github.com/openbao/openbao/pull/4742)]
* core/policies: Err when merging policies with different or removed Control Groups for the same path. GHSA-w9fh-5cq3-gq56. [[GH-4742](https://github.com/openbao/openbao/pull/4742)]
* core/seal: Prevent root namespace Shamir KEK overwrites during any namespace root key rotation resulting in cluster-wide denial of service. GHSA-xjrm-7q3h-qvj3. [[GH-4742](https://github.com/openbao/openbao/pull/4742)]
* core: Ensure non-LIST/SCAN operations do not end with `/` and LIST/SCAN operations end with `/`, yielding consistent canonical forms. GHSA-6746-jjxj-w8mv. [[GH-4742](https://github.com/openbao/openbao/pull/4742)]
* database/mysql: Prevent usage of `allowAllFiles` in connection string, allowing local file access. GHSA-g232-fw5f-824v. [[GH-4742](https://github.com/openbao/openbao/pull/4742)]
* sys/pprof: Forbid the usage of `debug=2` in `sys/pprof/goroutine`, as it can leak sensitive values. GHSA-cqgp-rm3g-rc9g. [[GH-4742](https://github.com/openbao/openbao/pull/4742)]
* ui: Validate OIDC provider redirect to external domain on error scenarios. GHSA-p9wc-mwjq-cj66. [[GH-4742](https://github.com/openbao/openbao/pull/4742)]

CHANGES:

* all: Future canonicalization-related issues will be treated as bugs and not security issues. GHSA-6746-jjxj-w8mv. [[GH-4742](https://github.com/openbao/openbao/pull/4742)]
* sdk/policyutil: Signature change for `ParsePolicies` to allow yielding parse errors. [[GH-4742](https://github.com/openbao/openbao/pull/4742)]

IMPROVEMENTS:

* sdk/framework: Introduction of `Canonicalizer` and related fields, allowing plugin authors to easily perform field-based canonicalizations. [[GH-4742](https://github.com/openbao/openbao/pull/4742)]

BUG FIXES:

* audit/file: Allow successful writes after file reopening. [[GH-4575](https://github.com/openbao/openbao/pull/4575)]
* core/ha: Force the physical cache to refresh when reading the leader so that a nil entry does not prevent standby nodes from discovering the leader. [[GH-4683](https://github.com/openbao/openbao/pull/4683)]
* core/namespaces: Fix failing child namespaces unseal sequence due to invalid storage prefixing. [[GH-4725](https://github.com/openbao/openbao/pull/4725)]
* core: Fix panic in `generate-root` handling when using an expired PGP key. [[GH-4724](https://github.com/openbao/openbao/pull/4724)]
* ui: Prevent OIDC redirect to an external domain when a namespace is not found. [[GH-4568](https://github.com/openbao/openbao/pull/4568)]


<details><summary><h2>What's Changed</h2></summary>

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/openbao/openbao/releases/tag/v2.7.4)


## 2.7.3 (2026-11-20)

Updated to upstream OpenBao **2.7.3**:

### SECURITY

* core/auth: Entity and group aliases of newly created auth mounts are now case-sensitive by default. GHSA-fgmw-h9wp-wc7g. [[GH-4550](https://github.com/openbao/openbao/pull/4550)]
* core/auth: Alias case-sensitivity can now be configured per auth mount via `case_sensitive_alias`. [[GH-4550](https://github.com/openbao/openbao/pull/4550)]
* core/listeners: Correctly handle forwarded client cert headers on the active node when a request was forwarded from a standby. GHSA-h8fh-pmch-cjww. [[GH-4550](https://github.com/openbao/openbao/pull/4550)]
* core/listeners: Ensure `disable_unauthed_rekey_endpoints` and `disable_unauthed_generate_root_endpoints` are enforced before forwarding a request to the active node. GHSA-h8fh-pmch-cjww. [[GH-4550](https://github.com/openbao/openbao/pull/4550)]
* core/listeners: Ensure `max_request_size`, `max_request_json_memory`, `max_request_json_strings` and `max_request_duration` continue to be enforced at the configured limit after forwarding a request to the active node. GHSA-h8fh-pmch-cjww. [[GH-4550](https://github.com/openbao/openbao/pull/4550)]

### IMPROVEMENTS

* secrets/transit: Support public key export for keys of type `external-key`. [[GH-4272](https://github.com/openbao/openbao/pull/4272)]

### BUG FIXES

* command/operator/raft: Fix snapshot saving discarding output when redirected to the active node. [[GH-4337](https://github.com/openbao/openbao/pull/4337)]
* command/operator/raft: Fix snapshot restoration failing silently when redirected to the active node. [[GH-4337](https://github.com/openbao/openbao/pull/4337)]
* command/operator/diagnose: Fix panic when `plugin_directory` is set in the configuration but does not exist. [[GH-4536](https://github.com/openbao/openbao/pull/4536)]
* core: Fix router not setting `logical.Request.MountAccessor`. [[GH-4434](https://github.com/openbao/openbao/pull/4434)]
* core/auth: Ensure control group wrapping tokens are single-use. [[GH-4510](https://github.com/openbao/openbao/pull/4510)]
* core/mounts: Ensure mount invalidations triggered by namespace creation on the active node do not race on standby nodes and cause double-mount errors. [[GH-4390](https://github.com/openbao/openbao/pull/4390)]
* core/leases: Ensure revocation of leases in child namespaces when their parent-namespace attributed token is revoked. [[GH-4373](https://github.com/openbao/openbao/pull/4373)]
* core/policies: Accept empty or omitted `controlled_capabilities` in Control Group factors and treat either case as applying to all operations. [[GH-4508](https://github.com/openbao/openbao/pull/4508)]
* core/namespaces: Ensure mount creation cannot overlap with a sealed namespace. [[GH-4376](https://github.com/openbao/openbao/pull/4376)]
* core/namespaces: Ensure mount creation cannot overlap with namespaces due to race conditions. [[GH-4376](https://github.com/openbao/openbao/pull/4376)]
* core/identity: Fix changes to one namespace’s group data deleting the group data of other namespaces on standby nodes when using `unsafe_cross_namespace_identity`. [[GH-4363](https://github.com/openbao/openbao/pull/4363)]
* core/external-keys: Close race window where standby nodes would miss config updates and keep stale KMS clients. [[GH-4400](https://github.com/openbao/openbao/pull/4400)]
* http: Include PATCH, HEAD, and HELP in CORS preflight responses so cross-origin requests using these methods succeed. [[GH-4412](https://github.com/openbao/openbao/pull/4412)]

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/openbao/openbao/releases/tag/v2.7.3)


## 2.7.2 (2026-10-27)

Updated to upstream OpenBao **2.7.2**:

### SECURITY

* auth/cert: Add resolve path canonicalization to CRL paths. GHSA-736f-82w7-hj22. [[GH-4323](https://github.com/openbao/openbao/pull/4323)]
* secrets/approle: Add resolve path canonicalization in Role ID paths. GHSA-736f-82w7-hj22. [[GH-4323](https://github.com/openbao/openbao/pull/4323)]
* secrets/identity: Ensure `client_type=public` is denied with `client_credentials=true` in the OIDC provider. GHSA-q824-44ff-f5j5. [[GH-4323](https://github.com/openbao/openbao/pull/4323)]
* secrets/ssh: Deny wildcards (`*`) in SSH certificate identity templating by default. Configurable via the `allow_wildcards_in_identity_templates` parameter. GHSA-h76r-48x5-36hg. [[GH-4323](https://github.com/openbao/openbao/pull/4323)]
* secrets/transit: Ensure imported key backup does not allow clobbering arbitrary keys through path traversal. GHSA-5pmx-2p74-x478. [[GH-4323](https://github.com/openbao/openbao/pull/4323)]

### IMPROVEMENTS

* ui: Add fields to configure external keys in PKI. [[GH-4306](https://github.com/openbao/openbao/pull/4306)]

### BUG FIXES

* core: Fix rate limit exempt paths being unresponsive during post-unseal. [[GH-4293](https://github.com/openbao/openbao/pull/4293)]
* core: Fix sudo-capable tokens failing sudo checks on their final use. [[GH-4158](https://github.com/openbao/openbao/pull/4158)]
* core/plugins: Fix transactions started by external plugins failing when using the PostgreSQL storage backend. [[GH-4177](https://github.com/openbao/openbao/pull/4177)]
* core/plugins: Ensure plugin backend reloading with `scope=global` actually performs a cluster-wide reload. [[GH-4221](https://github.com/openbao/openbao/pull/4221)]
* core/plugins: Avoid immediate plugin reloads on standbys after tuning a mount's version and wait for a direct node-local or `scope=global` reload instead. [[GH-4221](https://github.com/openbao/openbao/pull/4221)]
* core/namespaces: Fix namespace deletion failing after upgrading to v2.7.x from an earlier version. [[GH-4201](https://github.com/openbao/openbao/pull/4201)]
* auth/oidc: Fix login in direct callback mode by including the namespace in the redirect URI. [[GH-4199](https://github.com/openbao/openbao/pull/4199)]
* secrets/pki: Fix intermediate CSR generation for type `kms` not using the provided external key and generating an internally-stored private key instead. [[GH-4309](https://github.com/openbao/openbao/pull/4309)]
* kms/transit: Respect the `version` parameter when exporting a public key instead of fetching the latest version's one. [[GH-4297](https://github.com/openbao/openbao/pull/4297)]
* ui: Fix blank "key bits" dropdown when generating an ML-DSA key in PKI. [[GH-4305](https://github.com/openbao/openbao/pull/4305)]

<details>
<summary>

### What's Changed

</summary>

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/openbao/openbao/releases/tag/v2.7.2)


## 2.7.1 (2026-10-02)

Updated to upstream OpenBao **2.7.1**:

### SECURITY

* core: Prevent disclosure of `tls_acme_eab_mac_key` from `sys/config/state/sanitized`. GHSA-3237-j65r-m5rp. [[GH-4148](https://github.com/openbao/openbao/pull/4148)]
* core/audit: The unauthenticated "Root Token Generation" and "Rekey" endpoints (which are disabled by default) returned their response, even if audit logging failed. GHSA-q74w-hv5x-6hxf. [[GH-4148](https://github.com/openbao/openbao/pull/4148)]
* auth/approle: Ensure Secret ID cannot be used for authentication after expiration but before tidy is called. GHSA-7m59-mp95-w6ph. [[GH-4148](https://github.com/openbao/openbao/pull/4148)]
* auth/approle: Fix incorrect JSON-decode path when parsing login requests with form data bodies. GHSA-5v22-543h-wg96. [[GH-4148](https://github.com/openbao/openbao/pull/4148)]
* auth/cert: Fix omission of TLS connection propagation when calculating role-based quota. GHSA-5v22-543h-wg96. [[GH-4148](https://github.com/openbao/openbao/pull/4148)]
* auth/kubernetes: Ensure Service Account JWT is validated on renewal, preventing post-revoke usage. GHSA-gf3j-hm38-jhh5. [[GH-4148](https://github.com/openbao/openbao/pull/4148)]

### CHANGES

* packaging: Update the default server config included in Linux packages to use the `pebbledb` backend instead of the removed `file` backend. [[GH-4088](https://github.com/openbao/openbao/pull/4088)]

### BUG FIXES

* core/barrier: Persist updates to key rotation config on changes to `disabled` field. [[GH-4107](https://github.com/openbao/openbao/pull/4107)]
* core/grpc-invalidation: Ensure dispatcher lifecycle correctly handles active, standby state changes without locking conflicts. Resolves GRPC invalidation drops and pre-seal active node hangs. [[GH-4117](https://github.com/openbao/openbao/pull/4117)]
* storage/raft: Fix `auto_join` breaking on providers that include ports with their discovered addresses. [[GH-4113](https://github.com/openbao/openbao/pull/4113)]
* storage/postgresql: Switch to `pg_last_wal_replay_lsn()` for applied index value checks. [[GH-4118](https://github.com/openbao/openbao/pull/4118)]
* api: Honor the error backoff interval after failed `LifetimeWatcher` renewal attempts. [[GH-4036](https://github.com/openbao/openbao/pull/4036)]

<details>
<summary>

### What's Changed

</summary>

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/openbao/openbao/releases/tag/v2.7.1)


## 2.7.0 (2026-09-24)

Updated to upstream OpenBao **2.7.0**:

### SECURITY

* agent, proxy: Ensure the quit endpoint correctly requires the `X-Vault-Request` header when specified by listener configuration. GHSA-8gmq-wv9h-fcwp. [[GH-4065](https://github.com/openbao/openbao/pull/4065)]
* auth/cert, auth/kubernetes, auth/userpass, secrets/pki, core/policies, core/workflows: Use `ResolvePathOperation` to define canonical URLs for canonicalized resources. GHSA-fg5x-7whg-6c28. [[GH-4065](https://github.com/openbao/openbao/pull/4065)]
* core/plugins: Ensure plugin command name is relative to `plugin_directory` prior to executing. GHSA-j6wc-jpvg-xfxq. [[GH-4065](https://github.com/openbao/openbao/pull/4065)]
* core/plugins: Ensure writes to `sys/plugins/catalog/*` endpoints are restricted to the root namespace. GHSA-cg72-x35g-xfp8. [[GH-4065](https://github.com/openbao/openbao/pull/4065)]
* core/policies: Ensure denied ACL policy template evaluation returns an error and is not silently dropped. GHSA-hr5j-3j78-4vh2. [[GH-4065](https://github.com/openbao/openbao/pull/4065)]
* core/policies: Prevent cross-namespace policy resolution traversal in the LRU policy cache, allowing unintentional cross-namespace access. GHSA-mjch-vcw3-hhmf. [[GH-4065](https://github.com/openbao/openbao/pull/4065)]
* sdk: Prevent `TypeKVPair`, `TypeHeader` from leaking malformed request data into audit logs in plaintext. GHSA-8xxq-mq9m-xmhw. [[GH-4065](https://github.com/openbao/openbao/pull/4065)]
* secrets/pki: Forbid issuance of non-validated SANs through ACME. GHSA-x8fg-h69x-p28f. [[GH-4065](https://github.com/openbao/openbao/pull/4065)]
* ui: Remove support for `prompt=none` redirection in the OIDC provider. GHSA-2cjw-94fw-wqjx. [[GH-4065](https://github.com/openbao/openbao/pull/4065)]

### FEATURES

* **External Keys**: The PKI and Transit secret engines can now use KMS plugins to perform cryptographic operations without storing key material in OpenBao. [[GH-3956](https://github.com/openbao/openbao/pull/3956)]
  - Configure mappings to HSM or KMS-backed keys via the `/sys/external-keys` APIs and grant access to select mounts.
  - Use the PKI engine to sign certificates &co with external private keys.
  - Use the Transit engine to sign, verify, encrypt, and decrypt payloads with external key material.
  - Several KMS plugins provide support:
    - Support for PKCS#11-backed keys is included via the `kms-pkcs11` plugin available in openbao-plugins.
    - Support for Transit-backed keys is built-in. This is similar in concept to the built-in Transit seal.
    - Like Auto Seal support via KMS plugins, the interface is provider-agnostic: Develop plugins and enable support for additional providers at any time.
* **ML-DSA Support in PKI**: Introduces support for the ML-DSA (NIST's FIPS 204) signature algorithm for all CA, CSR, and leaf actions. [[GH-3903](https://github.com/openbao/openbao/pull/3903)]
  - ML-DSA is a widely standardized post-quantum cryptography (PQC) algorithm resistant to attacks from quantum computers.
  - Note that Go's OCSP implementation does not support ML-DSA so will be unusable with ML-DSA typed issuers.
* **ML-DSA Support in Transit**: Introduces support for the ML-DSA (NIST's FIPS 204) signature algorithm. [[GH-3909](https://github.com/openbao/openbao/pull/3909)]
  - Generate, import, and export keys of type `mldsa-44`, `mldsa-65` and `mldsa-87`.
  - Create and verify pure ML-DSA signatures.

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/openbao/openbao/releases/tag/v2.7.0)



## 2.6.2-r3 (2026-09-23)

Add-on-side revision (upstream stays **2.6.2**):

- Publishes a copy of `init.json` (root token + unseal key) to the add-on configuration folder (`addon_configs/2eafa696_openbao/init.json`), so it can be viewed and backed up from the Filebrowser add-on or the Samba `addon_configs` share without host console access. The live Raft database stays in the private data directory by design.
- New `addon_configs:rw` mapping.

## 2.6.2-r2 (2026-09-23)

Add-on-side revision (upstream stays **2.6.2**). The add-on options now mirror the configuration surface of the official [`openbao-helm`](https://github.com/openbao/openbao-helm) chart:

- New options: `log_format`, `ui`, `default_lease_ttl`, `max_lease_ttl`, `disable_mlock`, `dev_mode`, `dev_root_token`, `extra_args`, `telemetry_prometheus_retention`, `extra_config`, `ssl`.
- `extra_config` accepts a JSON object written as an additional server configuration file — the place for `seal` stanzas (KMS/transit auto-unseal).
- `telemetry_prometheus_retention` exposes Prometheus metrics at `/sys/metrics?format=prometheus` without authentication.
- New `ssl` option: native TLS listener using `/ssl/fullchain.pem` + `/ssl/privkey.pem`; certificate material is copied to `/data/openbao/tls` for the unprivileged server user and the CLI env switches to `https` + `BAO_CACERT`.
- Healthcheck is protocol-agnostic (works with and without `ssl`).
- DOCS.md: recipe for pinning OpenBao to the Home Assistant sidebar via `panel_iframe` (HA ingress cannot serve the OpenBao UI — absolute `/v1` API paths), plus KMS/transit auto-unseal examples.

## 2.6.2 (2026-09-22)

Updated to upstream OpenBao **2.6.2**:

### SECURITY

* core: Ensure internal operation types cannot be dispatched from inline authentication and workflows, preventing token creation. GHSA-rh46-vc3j-w2w3. [[GH-3831](https://github.com/openbao/openbao/pull/3831)]
* secrets/pki: Also enforce `allowed_ip_sans_cidr` on IP SANs from CSRs. GHSA-g892-p242-8g86. [[GH-3833](https://github.com/openbao/openbao/pull/3833)]

### BUG FIXES

* command/agent: Fix file sink chown failing unconditionally on Windows. [[GH-3733](https://github.com/openbao/openbao/pull/3733)]
* core: Prevent recovered panic in request handler due to uncanceled active context between initialization and standby/active enablement. [[GH-3623](https://github.com/openbao/openbao/pull/3623)]
* core: Propagate requests with wrap info to the active node. [[GH-3790](https://github.com/openbao/openbao/pull/3790)]
* core/identity: Write OIDC default keys into per-namespace storage. [[GH-3662](https://github.com/openbao/openbao/pull/3662)]
* core/namespaces: Fix fatal failures writing default OIDC keys on standby nodes during namespace creation. [[GH-3662](https://github.com/openbao/openbao/pull/3662)]
* sys/raw: Propagate delete and write requests to the active node. [[GH-3766](https://github.com/openbao/openbao/pull/3766)]
* sys/leases: Propagate renew, revoke and revoke-prefix requests to the active node by default. [[GH-3766](https://github.com/openbao/openbao/pull/3766)]
* sys/quotas: Fix broken `enable_rate_limit_audit_logging` option. [[GH-3673](https://github.com/openbao/openbao/pull/3673)]
* sys/workflows: Allow unauthenticated workflow execution without authentication. [[GH-3785](https://github.com/openbao/openbao/pull/3785)]
* audit/http: Fix error wrapping in header parsing so the underlying cause is not lost. [[GH-3746](https://github.com/openbao/openbao/pull/3746)]
* ui: Fix client-side validation for auth/userpass user creation. [[GH-3625](https://github.com/openbao/openbao/pull/3625)]

<details>

<summary> <h2> What's Changed </h2></summary>

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/openbao/openbao/releases/tag/v2.6.2)
