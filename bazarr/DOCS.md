## Getting Started

After installing and starting the add-on:

1. Open Bazarr via the **HA sidebar** (Ingress) or at `http://<your-ha-ip>:6767`
2. Configure Sonarr and Radarr connection in Settings
3. Set up your subtitle providers
4. Configure languages and quality profiles

## Configuration

### Options

| Option          | Type | Default         | Description                                     |
| --------------- | ---- | --------------- | ----------------------------------------------- |
| `env_vars`      | list | `[]`            | Custom environment variables (name/value pairs) |
| `PGID`          | int  | `0`             | Group ID for file permissions                   |
| `PUID`          | int  | `0`             | User ID for file permissions                    |
| `data_location` | str  | `/share/bazarr` | Path where Bazarr stores config and data        |
| `TZ`            | str  | `""`            | Timezone (e.g., `Europe/Bucharest`)             |
| `localdisks`    | str  | `""`            | Local drives to mount (e.g., `sda1,sdb1`)       |
| `networkdisks`  | str  | `""`            | SMB shares to mount (e.g., `//SERVER/SHARE`)    |
| `cifsusername`  | str  | `""`            | SMB username for network shares                 |
| `cifspassword`  | str  | `""`            | SMB password for network shares                 |
| `cifsdomain`    | str  | `""`            | SMB domain for network shares                   |

### Example Configuration

```yaml
PGID: 0
PUID: 0
TZ: "Europe/Bucharest"
data_location: "/share/bazarr"
```

## File Access

The add-on maps the following HA directories:

| HA Path         | Container Path                   | Access     |
| --------------- | -------------------------------- | ---------- |
| `/share/bazarr` | Configurable via `data_location` | Read/Write |
| `/media/`       | `/media/`                        | Read/Write |
| `/share/`       | `/share/`                        | Read/Write |
| Add-on config   | `/config`                        | Read/Write |

The add-on's own configuration folder is mounted from the Home Assistant add-on configuration directory into `/config` inside the container.

## Ports

This add-on runs with `host_network: true`; the web interface is served on the fixed host port below and cannot be remapped via the Network tab.

| Port   | Protocol | Description   |
| ------ | -------- | ------------- |
| `6767` | TCP      | Web interface |

## Troubleshooting

- **Permission errors on the data folder**: if you set a non-zero `PUID`/`PGID`, make sure the `data_location` folder is owned by that user, e.g. `chown -R <PUID>:<PGID> /share/bazarr`.
- **Web UI unreachable**: the add-on runs with `host_network: true`; check that port `6767` is free on the host and reachable at `http://<your-ha-ip>:6767`.
- **Subtitles not downloading/importing**: check that the Sonarr/Radarr connections point to the right address and port and that path mappings (`/media`, `/share`) match between the add-ons.

## Upstream Documentation

- [Bazarr Wiki](https://www.bazarr.media/)
- [LinuxServer Docker Image](https://github.com/linuxserver/docker-bazarr)
