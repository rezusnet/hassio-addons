## Getting Started

After installing and starting the add-on:

1. Open Prowlarr via the **HA sidebar** (Ingress) or at `http://<your-ha-ip>:9696`
2. Complete the setup wizard
3. Add your indexers (Torznab, Newznab)
4. Connect your PVR apps (Sonarr, Radarr, Lidarr, Readarr)

## Configuration

### Options

| Option          | Type | Default           | Description                                     |
| --------------- | ---- | ----------------- | ----------------------------------------------- |
| `env_vars`      | list | `[]`              | Custom environment variables (name/value pairs) |
| `PGID`          | int  | `0`               | Group ID for file permissions                   |
| `PUID`          | int  | `0`               | User ID for file permissions                    |
| `data_location` | str  | `/share/prowlarr` | Path where Prowlarr stores config and data      |
| `TZ`            | str  | `""`              | Timezone (e.g., `Europe/Bucharest`)             |
| `localdisks`    | str  | `""`              | Local drives to mount (e.g., `sda1,sdb1`)       |
| `networkdisks`  | str  | `""`              | SMB shares to mount (e.g., `//SERVER/SHARE`)    |
| `cifsusername`  | str  | `""`              | SMB username for network shares                 |
| `cifspassword`  | str  | `""`              | SMB password for network shares                 |
| `cifsdomain`    | str  | `""`              | SMB domain for network shares                   |

### Example Configuration

```yaml
PGID: 0
PUID: 0
TZ: "Europe/Bucharest"
data_location: "/share/prowlarr"
```

## File Access

The add-on maps the following HA directories:

| HA Path           | Container Path                   | Access     |
| ----------------- | -------------------------------- | ---------- |
| `/share/prowlarr` | Configurable via `data_location` | Read/Write |
| `/share/`         | `/share/`                        | Read/Write |
| Add-on config     | `/config`                        | Read/Write |

The add-on's own configuration folder is mounted from the Home Assistant add-on configuration directory into `/config` inside the container.

## Ports

This add-on runs with `host_network: true`; the web interface is served on the fixed host port below and cannot be remapped via the Network tab.

| Port   | Protocol | Description   |
| ------ | -------- | ------------- |
| `9696` | TCP      | Web interface |

## Troubleshooting

- **Permission errors on the data folder**: if you set a non-zero `PUID`/`PGID`, make sure the `data_location` folder is owned by that user, e.g. `chown -R <PUID>:<PGID> /share/prowlarr`.
- **Web UI unreachable**: the add-on runs with `host_network: true`; check that port `9696` is free on the host and reachable at `http://<your-ha-ip>:9696`.
- **Indexers not syncing to your PVR apps**: check that Sonarr/Radarr/Lidarr/Readarr point to this add-on's address and port and that path mappings are consistent.

## Upstream Documentation

- [Prowlarr Wiki](https://wiki.servarr.com/prowlarr)
- [Servarr Docker Guide](https://wiki.servarr.com/docker-guide)
- [LinuxServer Docker Image](https://github.com/linuxserver/docker-prowlarr)
