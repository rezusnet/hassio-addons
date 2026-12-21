# MinIO Add-on Documentation

## Getting Started

After installing the add-on:

1. Change the default `access_key` and `secret_key` in configuration.
2. Start the add-on.
3. Access the web console via the HA sidebar (ingress) or directly at `http://HA-IP:19001`.

## Configuration

| Option          | Type     | Default        | Description                  |
| --------------- | -------- | -------------- | ---------------------------- |
| `access_key`    | string   | `minioadmin`   | Root access key (username)   |
| `secret_key`    | password | `minioadmin`   | Root secret key (password)   |
| `data_location` | string   | `/share/minio` | Storage path for objects     |
| `TZ`            | string   |                | Timezone                     |
| `env_vars`      | list     | `[]`           | Custom environment variables |

### Example

```yaml
access_key: myaccesskey
secret_key: mysecretkey123
data_location: /share/minio
TZ: Europe/Brussels
```

## Ports

| Container Port | Host Port | Purpose                                           |
| -------------- | --------- | ------------------------------------------------- |
| 9000 (TCP)     | 19000     | S3 API endpoint — use this in client applications |
| 9001           | 19001     | Web console — accessible via HA ingress sidebar   |

## S3 API Access

The S3 API is available on host port 19000. Configure your S3 clients with:

- **Endpoint**: `http://YOUR-HA-IP:19000`
- **Access Key ID**: value of `access_key` config option
- **Secret Access Key**: value of `secret_key` config option
- **Region**: leave empty or use `us-east-1`

### Using with mc (MinIO Client)

```bash
mc alias set myha http://YOUR-HA-IP:19000 myaccesskey mysecretkey
mc ls myha/
mc mb myha/mybucket
mc cp file.txt myha/mybucket/
```

### Using with aws cli

```bash
aws --endpoint-url http://YOUR-HA-IP:19000 s3 mb s3://mybucket
aws --endpoint-url http://YOUR-HA-IP:19000 s3 cp file.txt s3://mybucket/
```

### Connecting from other add-ons

- **From HA add-ons (host_network)**: `http://localhost:19000`
- **From LAN clients**: `http://YOUR-HA-IP:19000`
- **Access key**: your configured `access_key`
- **Secret key**: your configured `secret_key`

Compatible with `aws cli`, `mc` (MinIO Client), `s3cmd`, and any S3-compatible client library.

## Storage

Objects are stored in the configured `data_location` path (default: `/share/minio`). This path is mapped to the HA `share` storage, which persists across add-on restarts.

For larger deployments, consider changing `data_location` to a mounted network drive.

## Environment Variables

Custom environment variables can be set via `env_vars`. Useful MinIO environment variables:

- `MINIO_BROWSER` — enable/disable console (`on`/`off`)
- `MINIO_SERVER_URL` — external URL for the S3 API (for TLS/reverse proxy)
- `MINIO_BROWSER_REDIRECT_URL` — external URL for console redirect

## Health Check

The add-on includes a built-in health check at `http://localhost:9000/minio/health/live`.
