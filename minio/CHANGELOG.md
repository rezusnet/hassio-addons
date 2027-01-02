<!-- markdownlint-disable -->
<!-- Changelog entries mirror upstream release notes verbatim; upstream formatting is intentionally preserved, so style rules are disabled for this file. -->

## RELEASE.2027-01-01T00-00-00Z (2027-01-02)

Updated to upstream MinIO **RELEASE.2027-01-01T00-00-00Z**:

SILO 20270101 fixes conditional object writes and reads, batch expiration and key rotation filters, notification replay, and S3 Select results. The package version is `20270101000000.0.0`. The storage format is unchanged.

> [!WARNING]
> **Defer this upgrade if you purge delete markers by exact version across sites.** A delayed marker can hide the current object at one site. Pause affected purges, retain version IDs and replication logs, and check both current and historical reads at every site. A rollback may leave the divergence in place. [#217](https://github.com/pgsty/silo/issues/217)

> [!IMPORTANT]
> **Stop affected batch expiration and key rotation jobs before upgrading.** Compare saved jobs with the original YAML before resuming. Earlier servers could drop an explicit zero size bound or a `kmskey` filter when saving a job. Recreate affected jobs with verified filters. SILO cannot recover omitted values.

### Upgrade and rollback

1. Back up data, configuration, IAM, certificates, the KES backend and key history, notification target IDs and queues. Retain the previous packages. Review lifecycle rules, notification table schemas and replica state.
2. Verify the release files and stage the same version on every node. Drain writes and pause mirrors at both ends. Stop, upgrade and start all nodes together. Allow for downtime.
3. Run `silo healthcheck ready` and `silo healthcheck cluster`. Check application access, encrypted writes and reads, current and historical versions, and the first notification after restart. Compare replicas before resuming mirrors.
4. If access or data changes unexpectedly, stop the rollout. Preserve volumes, queues and keys. Restore the previous verified packages and configuration on all nodes, then repeat the checks. Reconcile missed events and divergent replicas separately.

### Object operations and retention

- Conditional creates on cold, odd-sized erasure sets avoid duplicate writes. Keep the original conditions when retrying a 503. Bulk deletes check each ETag under the write lock. Inspect per-object errors even after HTTP 200.
- Batch expiration uses the object size reported by HEAD, including for compressed and encrypted multipart uploads. Omit unused bounds. Explicit bounds must be positive signed 64-bit integers and exclude equality. A match on the latest version can remove the entire history. [#546](https://github.com/pgsty/silo/pull/546)
- Batch rotation matches `kmskey` and legacy `kmskeyid` against the source key. Omit unused filters. Empty or conflicting key IDs are rejected. Both time boundaries are exclusive. [#548](https://github.com/pgsty/silo/pull/548) and [#549](https://github.com/pgsty/silo/pull/549)
- GET and HEAD handle ETag lists and prioritize a failed `If-Match` over a cache hit. Encrypted ZIP entries use the public ETag for conditional HEAD. Other fixes cover zero-byte objects, ZIP pagination, multipart uploads with gaps, and encrypted POST responses.
- FTP and SFTP directory removal stays within the directory and its subtree. To upload into a new directory over SFTP, create the directory first.

### Replication, notifications and monitoring

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/pgsty/silo/releases/tag/RELEASE.2027-01-01T00-00-00Z)


## RELEASE.2026-12-26T00-00-00Z (2026-12-26)

Updated to upstream MinIO **RELEASE.2026-12-26T00-00-00Z**:

SILO 20261226 restores notification rules after transient startup failures, avoids accidental bucket changes on unsupported S3 requests and speeds up prefix listings in wide versioned buckets. The package version is `20261226000000.0.0`.

> [!WARNING]
> **Defer upgrades for sites that purge delete markers by exact version across replicas.** In [#217](https://github.com/pgsty/silo/issues/217), a delayed marker creation can arrive after the purge and hide the current object at one site. In controlled tests, one site kept returning `NoSuchKey` for at least 1,050 seconds while the other sites returned data. The original version remained readable by ID. Both 20261216 and 20261226 showed this divergence. Restarting, upgrading or rolling back did not reliably repair it. Pause further purges on affected keys, preserve version IDs and replication logs, and verify both current and historical reads at each site.

### Upgrade and rollback

1. Preserve independent backups, IAM and bucket configuration, certificates, the KES backend and key history, notification queues and previous packages. For installations older than 20261216, first follow the [20261216 checklist](https://silo.pgsty.com/release/silo/20261216/#upgrade). Review lifecycle rules and quotas. Pause mirrors at both ends.
2. Verify the release files, stage the **same version on every node** and drain traffic. Stop and start the entire distributed cluster together. Plan for an interruption. Mixed-version rolling upgrades are unsupported.
3. Check `silo healthcheck ready` and `silo healthcheck cluster`. Test application permissions, historical reads, an encrypted write and readback, listings, and the first notification after restart. Compare replicas and review fresh mirror previews before resuming.
4. On an unexpected change in access or data, stop the rollout. Keep the volumes, queues and key store intact. Restore the previous verified 20261216 package and configuration across the entire cluster, then repeat the checks. Recover missed events and reconcile divergent versions separately.

### Notifications and startup

- [#434](https://github.com/pgsty/silo/issues/434) restores rules once bucket metadata becomes readable. Affected requests fail before modifying data if metadata remains unreadable. Deleted bucket names can be reused during recovery. Imported rules take effect immediately. See [#443](https://github.com/pgsty/silo/pull/443) and [#445](https://github.com/pgsty/silo/pull/445).
- With `MINIO_SYNC_BOOT=on`, requests wait for startup before checking notification readiness. During asynchronous startup, retry `503 XMinioServerNotInitialized` with backoff.
- **A successful PUT does not guarantee webhook delivery.** Events can be lost without a persistent queue or when the queue is full. With a limit of eight and 24 accepted writes during a simulated outage, just eight events replayed. Size persistent storage per target and node, alert on backlog, disk capacity and `minio_notification_events_errors_total`, make receivers idempotent and reconcile against business records. Defer adoption where missed events cannot be recovered.

### Listings, S3 and identity

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/pgsty/silo/releases/tag/RELEASE.2026-12-26T00-00-00Z)


## RELEASE.2026-12-16T00-00-00Z.5 (2026-12-23)

- Runtime HA integration moved into the shared `ha_common.sh` module (`ha::apply_tz`, `ha::env_vars`, `ha::secret`, `ha::require`, `ha::export_options`; option export is loaded from `/run/ha.env` instead of rewriting scripts); the duplicated per-script blocks were removed.

## RELEASE.2026-12-16T00-00-00Z.4 (2026-12-23)

- Migrate to the Supervisor 2026.07 app-based mapping names (`app_config` / `all_app_configs` / `local_apps`) and pin `homeassistant: 2026.7.0`.

## RELEASE.2026-12-16T00-00-00Z.3 (2026-12-23)

- Build: shared `.templates/` scripts are copied via the named `templates` build context (`COPY --from=templates`) — no image content change.

## RELEASE.2026-12-16T00-00-00Z.2 (2026-12-16)

Updated to upstream MinIO **RELEASE.2026-12-16T00-00-00Z**:

### Before upgrading

- When using KES with Vault or OpenBao Transit, upgrade every KES node
  and close the rollback window before rotating the wrapping key.
  KES 20261207070000 cannot read entries wrapped with Transit v2 or later.
  Keep earlier wrapping key versions available for existing entries.
- A stored object such as `reports` can have independent children such as
  `reports/2025.csv`. Listings, usage scans and lifecycle rules can now see
  previously omitted children. Check expiration rules and quota headroom
  before starting the server. Pause mirrors in both directions, upgrade
  both sites and clients, then rebuild inventories from page one. Compare
  destination-only keys with independent records before resuming jobs.
  ([#396](https://github.com/pgsty/silo/pull/396))
- If the latest object or a mutable version is ambiguous, reads can return
  HTTP 503. Restore the unavailable drives or pools and retry. A known,
  immutable version can still be read when its history is verifiable.
- Plan a maintenance window. Pause writes, install the same verified
  binary on all storage peers and restart them together. A single upgraded
  node can wait indefinitely for peers with matching binaries. Reserve
  rolling restarts for maintenance on the same version.
- Before restoring traffic, confirm that every node is ready and all
  drives are online. Run two consecutive rounds of signed S3 writes and
  cross-node readbacks through every node. Check the current version
  before retrying a timed-out write. Run a fresh mirror dry run in each
  direction before enabling automatic removal.
- If the backend policy restricts probes to the exact key `probeobject`,
  allow writes, reads and deletes on `probeobject-*` under the configured
  tier prefix. Unversioned buckets need no additional API permissions.
  For S3 and MinIO, each SILO deployment reuses a small set of probe keys.
  If bucket versioning is suspended, deleting a probe by key can leave a
  delete marker with version ID `null`.
- S3 requests with bodies and no header or query signature, including
  form-signed POST uploads, share a per-node concurrency limit. Reduce
  concurrency and retry with backoff if the server returns HTTP 429.
- Snowball imports use the import time for versioned, versioning-suspended
  and object-locked buckets. Check version order before resuming jobs that
  compare object timestamps. Unversioned imports can retain archive times.
- Fan-out uploads inherit retention from the signed form or bucket default.
  Check each result before retrying. Entries that specify `retention` or
  `retainUntil` individually fail without invalidating successful entries.


[Source and upgrade notes](https://github.com/pgsty/silo/blob/863e1f307ed264f79dbb4a54f49e31d99c9c9e2e/CHANGELOG.md)

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/pgsty/silo/releases/tag/RELEASE.2026-12-16T00-00-00Z)


## RELEASE.2026-12-07T07-00-00Z.2 (2026-12-07)

Updated to upstream MinIO **RELEASE.2026-12-07T07-00-00Z**:

**SILO Server 20261207** (`RELEASE.2026-12-07T07-00-00Z`, package `20261207070000.0.0`, Helm chart `7.3.0`) is a security, multi-pool consistency, storage reliability, and Kubernetes deployment release following `20261112`, built from [`ce33110a0f5b`](https://github.com/pgsty/silo/commit/ce33110a0f5b7a16a162846ade0e1b07117266c8) on **Go `1.27.4`** with embedded **SILO Console `v2.8.2`**, **mcli `20261207`** (`RELEASE.2026-12-07T07-00-00Z`), **silo-pkg `v3.17.3`**, and optional external **KES `20261207`** (`RELEASE.2026-12-07T07-00-00Z`).

[Source Tag](https://github.com/pgsty/silo/tree/RELEASE.2026-12-07T07-00-00Z) · [Full Changelog](https://github.com/pgsty/silo/blob/RELEASE.2026-12-07T07-00-00Z/CHANGELOG.md) · [Diff since 20261112](https://github.com/pgsty/silo/compare/RELEASE.2026-11-12T00-00-00Z...RELEASE.2026-12-07T07-00-00Z) · [Release Notes (EN)](https://silo.pgsty.com/release/silo-20261207/) · [Release Notes (ZH)](https://silo.pgsty.com/zh/release/silo-20261207/) · [Component Matrix](https://silo.pgsty.com/compatibility/versions/#server-20261207)

### Coordinated Stack

| Component | Version | Commit / Reference |
| --- | --- | --- |
| SILO Server | `RELEASE.2026-12-07T07-00-00Z` (`20261207070000.0.0`) | [`ce33110a0f5b`](https://github.com/pgsty/silo/commit/ce33110a0f5b7a16a162846ade0e1b07117266c8) |
| Embedded / Standalone Console | `v2.8.2` | [`2e9e7c17f5ef`](https://github.com/pgsty/silo-console/commit/2e9e7c17f5efe584b9119f51d498b7284eaa2f5e) |
| Bundled / Standalone `mcli` | `RELEASE.2026-12-07T07-00-00Z` (`20261207070000.0.0`) | [`3713ca1e713e`](https://github.com/pgsty/mc/commit/3713ca1e713edd143c588bc6d97167fe07b00e99) |
| Shared Package (`silo-pkg`) | `v3.17.3` | [`69d06355f82b`](https://github.com/pgsty/silo-pkg/commit/69d06355f82ba891824278f25721edfa9e29d69f) |
| Optional External KES | `RELEASE.2026-12-07T07-00-00Z` (`20261207070000.0.0`) | [`227f3239e0d1`](https://github.com/pgsty/kes/commit/227f3239e0d13592ab7cced8f31c8e455e38aaf9) |
| Standalone Helm Chart | `helm/silo 7.3.0` | [`helm/silo`](https://github.com/pgsty/silo/tree/RELEASE.2026-12-07T07-00-00Z/helm/silo) |
| Go / Upstream S3 SDK | Go `1.27.4` / `minio-go/v7` | `v7.4.2-0.20261201125331-e5ff8843d678` |

### Security, KMS & IAM Authorization

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/pgsty/silo/releases/tag/RELEASE.2026-12-07T07-00-00Z)


## RELEASE.2026-11-12T00-00-00Z.2 (2026-11-12)

Updated to upstream MinIO **RELEASE.2026-11-12T00-00-00Z**:

SILO Server 20261112 is a security and correctness release after 20261109, built from `44e848fedf8cec3d8c0da4b1aa8422390a2b7a8b` with Go 1.27.4, embedded Console 2.7.2, mcli 20261112, and silo-pkg 3.16.1. Package version: `20261112000000.0.0` (Helm chart `7.0.5`).

### Security Advisories Addressed

- **`SN-2026-020` (Critical):** Reject dot-segment, backslash, control-character, and non-canonical keys in S3 `DeleteObjects` across single-pool and multi-pool deployments; route all explicit `VersionId` deletes and unaddressed deletes that could replace a locked `null` version through single-object validation; enforce Object Lock across suspended/prefix-excluded replication targets (`b3e69bca2`, `cf486df66`). [Advisory](https://silo.pgsty.com/blog/security/20261110-bulk-delete-path-traversal/).
- **`SN-2026-021` & `SN-2026-025` (High):** Preserve existing service-account inline session policies when `UpdateServiceAccount` omits `newPolicy` while resetting inheritance on explicit empty documents (`{}` / `{"Statement":[]}`), replicate stored service-account policy modes across sites instead of rendered parent policies (`da8d8a54b`), preserve disabled service-account and group status during `ImportIAM`, normalize versionless inline policies to `"2012-10-17"`, and pair with Console `2.7.2` (`c11bfda8f`, `1d714834c`, `44e848fed`). [SN-2026-021](https://silo.pgsty.com/blog/security/20261110-svcacct-inline-policy-preservation/) · [SN-2026-025](https://silo.pgsty.com/blog/security/20261111-iam-import-status-and-console-policy/).
- **`SN-2026-022` (Critical):** Authenticate `DeleteObjectTagging` before local lookup or replication proxying; inspect and authorize stored tags across every present active-active replica before proxied `GET`/`PUT`/`DELETE ?tagging` while tolerating missing lagging peers and failing closed on unreadable targets; gate `x-amz-tagging-count` and `X-Amz-Object-Lock-*` headers on local and proxied `GET`/`HEAD` (`14ecb222e`, `67a90dfef`, `293ab78b4`, `c39605d4f`, `ea37a7e8b`). [Advisory](https://silo.pgsty.com/blog/security/20261111-tagging-replication-proxy-auth/).
- **`SN-2026-023` (High):** Enforce the 15-minute `X-Amz-Date` clock-skew window and signed-header coverage on `Authorization`-authenticated `STREAMING-UNSIGNED-PAYLOAD-TRAILER` uploads (keeping anonymous public-bucket streams intact), and populate `s3:signatureversion` / `s3:authType` across trailer streaming modes (`14ecb222e`, `296c9710b`). [Advisory](https://silo.pgsty.com/blog/security/20261111-streaming-unsigned-trailer-replay/).
- **`SN-2026-024` (High):** Authorize `GetObjectAttributes` and read-only `.zip` archive requests (`x-minio-extract: true` on `GET`, `HEAD`, `ListObjectsV2`) against stored `UserTags`, require `s3:GetObject` on the archive before member listing, and make read-time `.zip` index construction strictly in-memory (`f746d0707`, `296c9710b`). [Advisory](https://silo.pgsty.com/blog/security/20261111-attributes-and-archive-tag-authz/).

### Storage, Lifecycle, Migration, and Encryption Fixes

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/pgsty/silo/releases/tag/RELEASE.2026-11-12T00-00-00Z)


## RELEASE.2026-11-09T00-00-00Z.2 (2026-11-10)

Updated to upstream MinIO **RELEASE.2026-11-09T00-00-00Z**:

SILO Server 20261109 is a maintenance release after 20261026, built from `d998292387ccf1d2907749e0fb1575ef5fb93fda` with Go 1.27.3, embedded Console 2.7.0, mcli 20261109 and silo-pkg 3.16.0. Package version: `20261109000000.0.0`.

### Changes

- Reconcile lifecycle decisions, version history, Object Lock and remote-tier ownership across pools; protect shared tier data and clean up only the intended restored copy or exact key.
- Stage native restores without holding an object write lock throughout download; validate ownership before publication and bound synchronous cancellation cleanup before background recovery.
- Enforce Object Lock during S3 bulk version deletion, including directory null versions and protection held by another pool. Replicated deletion obeys destination retention and legal hold.
- Bind batch execution to the authenticated submitter's current permissions; pause on unavailable authorization dependencies, retry discovery and preserve completed jobs.
- Align single-pool object locks, fix CopyObject lock ordering and evaluate multipart initiation conditions against the current object.
- Update persisted IAM edits, long-DN LDAP login, embedded Console login with LDAP, webhook reloads, partial-view reads and healing behavior.
- Ship Windows ZIP archives, six Linux packages, standard and distroless multi-architecture images, SBOMs and workflow provenance. RPMs are GPG-signed before final package checksums and attestations are regenerated.

### Upgrade requirements and costs

1. Stop batch submissions and drain or cancel unfinished jobs before changing versions. Resubmit unfinished legacy jobs after all nodes upgrade. New submitter-bound manifests and reports cannot be resumed by 20261026; do not downgrade with pending or paused new jobs. [Batch upgrade checklist](https://silo.pgsty.com/administration/batch-framework/#upgrade-20261109).
2. A single pool whose erasure sets do not all occupy the same host set requires a drained restart, rather than mixed old/new lock domains. Pause new restores during mixed-version operation: upgraded nodes return `503` while any peer is old or unreachable. Full multi-pool protection requires every serving node to upgrade.
3. `ready` and `cluster` do not independently prove that a restarted node can serve S3. Perform bounded signed writes and readback through every node before resuming applications, preserving peer discovery during bootstrap. [Healthcheck contract](https://silo.pgsty.com/operations/monitoring/healthcheck-probe/#native-probe).
4. With `helm upgrade --reuse-values`, explicitly set `image.tag=RELEASE.2026-11-09T00-00-00Z`.

Physical version removal in Object Lock buckets now checks each item under its mutation lock. This intentionally increases large-batch deletion latency; a bounded Linux ARM64 two-pool check measured about 202→310ms per 1,000 removable versions. Ordinary buckets and delete-marker creation keep the bulk path. Local disk timings varied materially even when testing the same binary against itself; these tests are not production capacity or tail-latency guarantees.

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/pgsty/silo/releases/tag/RELEASE.2026-11-09T00-00-00Z)


## RELEASE.2026-10-26T00-00-00Z.2 (2026-10-27)

Updated to upstream MinIO **RELEASE.2026-10-26T00-00-00Z**:

SILO 20261026 is the coordinated Server release with mcli 20261026, Console v2.5.1 and silo-pkg v3.15.2. PGSTY KES 20261026 is available as the optional external key service.

Tag: `RELEASE.2026-10-26T00-00-00Z` · Package version: `20261026000000.0.0` · Source: `c3ad836aed0d8a7d23c2e44a5eaa3009d08525e3`.

### English

Changes since Server 20261018:

- Restore LDAP login for normalized DNs with an impossible ASCII filename component over 255 bytes, while retaining fail-closed handling for unreadable revocation records and other storage errors (#250). Improve IAM policy reload locking and cancellation propagation.
- Make built-in policy Reset immediately restore the native definition. Reload committed policy state on peer/etcd notifications so delayed notifications preserve subsequent edits. Read live bucket inventory for Console refresh; object usage remains scanner-derived.
- Preserve the authoritative multi-pool object copy when ordinary or bulk deletion cleanup fails; improve delete-marker placement and protect referenced tier objects (#257 / #256).
- Retain tier payloads when lifecycle expiration only creates a delete marker, including non-null versions in versioning-suspended buckets (#253 / #252).
- Preserve the FULL_OBJECT checksum type when replicating multipart CRC objects, preventing BadDigest at the destination (#255 / #254).
- Forward storage-RPC deletion options required by overwrite rollback. Preserve established drive/RPC deadlines, cancellation, object locking, read quorum and healing policy.
- Embed Console v2.5.1 with the 2.5 interface, permissions, task and identity-management improvements, high-latency diagnostics, and subsequent group/OIDC/session/export/ZIP/accessibility fixes. Select released mcli 20261026 and silo-pkg v3.15.2, including identity-aware client caches, resync/batch observation and exit-code repairs, alias regions and upstream SDK fixes.
- Build with Go 1.27.3 and upstream minio-go `v7.4.2-0.20261025165926-320af050c445` (a pinned commit, not a v7.4.2 tag). Refresh SFTP, etcd, NATS and cloud dependencies; preserve Kafka protocol 2.1 defaults and legacy DARE v1 reads. Ship Windows ZIP archives, native Linux packages, SBOMs and provenance; correct RPM fingerprint verification in finalization. Standard images bundle mcli 20261026 and static curl 8.23.0 and apply the documented certificate-trust mitigation.

Upgrade all participating Server processes and replication sites as a coordinated stack. Back up IAM state, configuration and encryption keys; verify LDAP/OIDC login, policy Reset, bucket refresh, replication, versioned reads and encrypted-object decryption. Update mcli automation for `pending` batch states and nonzero partial resync mutation exits. A successful query of an already Failed/Canceled resync job still exits zero.

A timeout does not prove that underlying I/O stopped or that a write failed to commit. Late commits, delayed rollback and stale values/tags remain possible after partial failure, lease loss or partitions. This release adds no distributed fencing or strict cross-pool read recovery and cannot restore previously lost data. Durable multipart listing (#79 / #217) and webhook hot reload (#249) are not included; #251 remains open. Earlier candidate test totals do not certify the final source.

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/pgsty/silo/releases/tag/RELEASE.2026-10-26T00-00-00Z)


## RELEASE.2026-10-18T00-00-00Z.2 (2026-10-19)

Updated to upstream MinIO **RELEASE.2026-10-18T00-00-00Z**:

SILO **20261018000000** improves authorization, data-movement safety, and recovery from inconsistent object metadata. This release also includes clearer S3 errors and faster policy evaluation through silo-pkg v3.14.3.

### What's changed

- **Stronger Object Lock protection.** Retention updates now enforce the required permissions and request conditions, and protected versions are checked before in-place or version-addressed writes. These fixes address retention bypasses and overwrite paths in [#234](https://github.com/pgsty/silo/pull/234) and [#235](https://github.com/pgsty/silo/pull/235).
- **More consistent IAM authorization.** Administrative credential operations respect explicit denies, session restrictions, and parent-account boundaries. Restricted credentials cannot create broader service accounts under built-in authorization. See [#242](https://github.com/pgsty/silo/pull/242).
- **Durable, scoped STS revocation.** Administrative revocation discovers persisted identities, propagates revocation records to sibling processes and replication peers, and recovers missed updates through refresh and healing.
- **Safer rebalance and decommission.** Moving an older copy no longer overwrites a newer destination copy. Migration preserves delete markers and removes only confirmed moved versions, protecting concurrent source updates. This incorporates [#248](https://github.com/pgsty/silo/pull/248), with further migration safeguards.
- **More reliable object listings.** LIST recovery checks eligible ambiguous entries against the locked read path, preserves directory and common-prefix entries, and bounds lock waits. See [#221](https://github.com/pgsty/silo/pull/221) and [#239](https://github.com/pgsty/silo/pull/239).
- **Better error handling and cleanup.** Missing commit metadata returns a retryable `503 SlowDownWrite`; reused metadata fields are cleared; stale multipart-upload timestamps and empty upload directories are handled correctly. Checksum errors identify the algorithm, and the embedded Console preserves wrapped S3 errors. See [#232](https://github.com/pgsty/silo/pull/232), [#233](https://github.com/pgsty/silo/pull/233), [#236](https://github.com/pgsty/silo/pull/236), and [#238](https://github.com/pgsty/silo/pull/238).
- **Faster policy evaluation.** [silo-pkg v3.14.3](https://github.com/pgsty/silo-pkg/releases/tag/v3.14.3) reduces admin-action classification overhead while preserving authorization decisions. The many-bucket policy microbenchmark improved by about 82%; application gains depend on workload.

Built with Go 1.27.2, embedded Console v2.4.2, silo-pkg v3.14.3, and upstream minio-go v7.4.1. Use [mcli 20261018](https://github.com/pgsty/mc/releases/tag/RELEASE.2026-10-18T00-00-00Z) for administration.

### Before upgrading

The supported combination is the maintained PGSTY SILO, Console, mcli, and silo-pkg stack. Coordinate the upgrade across all server processes and replication sites. Mixing old and new binaries against one IAM backend, and rolling downgrades, are unsupported.

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/pgsty/silo/releases/tag/RELEASE.2026-10-18T00-00-00Z)


## RELEASE.2026-09-16T00-00-00Z.2 (2026-10-16)

Updated to upstream MinIO **RELEASE.2026-09-16T00-00-00Z**:

SILO 20260916 is a security and correctness release following `RELEASE.2026-09-03T13-18-01Z`, built from [`2a4d51406b7ed87af5fe6fe0f801f3290f96eb3c`](https://github.com/pgsty/silo/commit/2a4d51406b7ed87af5fe6fe0f801f3290f96eb3c). The package version is `20260916000000.0.0`.

### Highlights

- **Authentication and policies:** reject unsigned `x-amz-*` operation headers, verify header-bound presigned payloads, and align signature-age and payload-hash conditions with authenticated values. Shared policy fixes preserve distinct Deny statements and avoid exponential wildcard matching. See [SN-2026-011 through SN-2026-014](https://silo.pgsty.com/about/security-advisories/).
- **Durable IAM revocation:** retain deletion revisions, membership grant times and parent revocation boundaries so stale replication events and old child credentials cannot cross retained revocations. Peer notifications reload committed state. Password self-service now checks `admin:ChangeMyPassword` separately from `admin:CreateUser`.
- **Multi-pool consistency:** evaluate conditional PUT and multipart completion against the logical current object; honor single-object conditional DELETE; reconcile addressed-version deletion and independently ordered tags/Object Lock metadata across pools. Rebalance and decommission preserve object tags and their revisions for ordinary and multipart objects ([`fced86303`](https://github.com/pgsty/silo/commit/fced8630365fd57d6116c595b65252bcd12e13be)).
- **Listing and delete-marker repairs:** retain a quorate null version when a newer minority would hide it; require majority-confirmed absence for missing-version purge retries; preserve marker replication/purge metadata through healing; recheck queued marker creations under the replication lock; and report a purged data version without incorrectly identifying it as a delete marker ([`8d06424b1`](https://github.com/pgsty/silo/commit/8d06424b126b4ac640cd076a4585b66f2ec753a6), [`eb4f5e5b3`](https://github.com/pgsty/silo/commit/eb4f5e5b3178da42b8b5137acfded62c35f6e3b2), [`254b19ac0`](https://github.com/pgsty/silo/commit/254b19ac071ba0afc178c875aa1681bc9e9c07af), [`358ab38fb`](https://github.com/pgsty/silo/commit/358ab38fb0876d10420373d88af99a1413e65e93)).
- **Encrypted and federated copies:** preserve raw SSE-C replicas, logical multipart sizes, lock/tag revisions and key-rotation checksums; prevent new compressed SSE-C writes; bind federated CopyObject checksums, version and timestamps to the actual destination write.
- **Replication and configuration:** repair ordered tag deletion, marker purge/MRF recovery, resync counters and cancellation, bucket metadata convergence and CORS export/import. Prevent transport-only `aws-chunked` from being stored as object encoding.
- **Multipart discovery:** add durable, quorum-checked listing and preflight with global prefix, delimiter and pagination behavior. **Legacy remains the default.** Strict mode is enabled only through `MINIO_API_MULTIPART_LISTING=strict` after the documented upgrade and capacity checks ([#198](https://github.com/pgsty/silo/pull/198), [#213](https://github.com/pgsty/silo/pull/213)).

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/pgsty/silo/releases/tag/RELEASE.2026-09-16T00-00-00Z)


## RELEASE.2026-10-15T00-00-00Z.2 (2026-10-15)

Updated to upstream MinIO **RELEASE.2026-10-15T00-00-00Z**:

SILO 20261015 is the first formal Server release containing the Object Lock fixes from [#234](https://github.com/pgsty/silo/pull/234) and [#235](https://github.com/pgsty/silo/pull/235). Object Lock users should upgrade promptly.

Release notes: [English](https://silo.pgsty.com/blog/release/silo-20261015/) · [中文](https://silo.pgsty.com/zh/blog/release/silo-20261015/).

The release enforces retention authorization, protects immutable versions during writes, and rejects Object Lock preflight read failures. Authorized GOVERNANCE bypass requires the retention permission, bypass permission, and explicit bypass request. Active COMPLIANCE retention and legal holds remain protected. [#237](https://github.com/pgsty/silo/pull/237) makes the existing Object Lock regression suite with the race detector a mandatory step before release builds or uploads.

Upgrade every node and replication site that accepts writes. An upgrade does not restore already overwritten data or previous retention metadata. See the [security advisory](https://silo.pgsty.com/blog/security/20260926-governance-retention-bypass/) and [repair design](https://silo.pgsty.com/blog/design/governance-retention-bypass-repair/) for scope and compatibility.

This release includes the full merged Server change set since 20260916, including scanner response, legacy metadata decoder, checksum, event-target, and Go/toolchain changes. The generated changelog follows below; the [complete source comparison](https://github.com/pgsty/silo/compare/RELEASE.2026-09-16T00-00-00Z...RELEASE.2026-10-15T00-00-00Z) includes documentation and test changes as well.

- Source: `7a3ca0f82100cce06289a465f54139da2639f642`
- Package version: `20261015000000.0.0`
- Server tag: `RELEASE.2026-10-15T00-00-00Z`
- Official containers: `docker.io/pgsty/silo:RELEASE.2026-10-15T00-00-00Z` and `docker.io/pgsty/silo:RELEASE.2026-10-15T00-00-00Z-distroless`
- Classic multiarch digest: `sha256:aaac6bce13eb99316b3c88bd20143fc3c38ab607585256a411a095c44ee57f62`
- Distroless multiarch digest: `sha256:70cac541c5a928be5cd16d6b8732d85ac06e891a0e3d9956a745381330692fc6`

Both indexes include `linux/amd64` and `linux/arm64`. Anonymous registry checks confirmed that `latest` and `distroless` resolve to their respective versioned index digests.


### Validation and acceptance

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/pgsty/silo/releases/tag/RELEASE.2026-10-15T00-00-00Z)


## RELEASE.2026-09-16T00-00-00Z.2 (2026-09-21)

Updated to upstream MinIO **RELEASE.2026-09-16T00-00-00Z**:

SILO 20260916 is a security and correctness release following `RELEASE.2026-09-03T13-18-01Z`, built from [`2a4d51406b7ed87af5fe6fe0f801f3290f96eb3c`](https://github.com/pgsty/silo/commit/2a4d51406b7ed87af5fe6fe0f801f3290f96eb3c). The package version is `20260916000000.0.0`.

### Highlights

- **Authentication and policies:** reject unsigned `x-amz-*` operation headers, verify header-bound presigned payloads, and align signature-age and payload-hash conditions with authenticated values. Shared policy fixes preserve distinct Deny statements and avoid exponential wildcard matching. See [SN-2026-011 through SN-2026-014](https://silo.pgsty.com/about/security-advisories/).
- **Durable IAM revocation:** retain deletion revisions, membership grant times and parent revocation boundaries so stale replication events and old child credentials cannot cross retained revocations. Peer notifications reload committed state. Password self-service now checks `admin:ChangeMyPassword` separately from `admin:CreateUser`.
- **Multi-pool consistency:** evaluate conditional PUT and multipart completion against the logical current object; honor single-object conditional DELETE; reconcile addressed-version deletion and independently ordered tags/Object Lock metadata across pools. Rebalance and decommission preserve object tags and their revisions for ordinary and multipart objects ([`fced86303`](https://github.com/pgsty/silo/commit/fced8630365fd57d6116c595b65252bcd12e13be)).
- **Listing and delete-marker repairs:** retain a quorate null version when a newer minority would hide it; require majority-confirmed absence for missing-version purge retries; preserve marker replication/purge metadata through healing; recheck queued marker creations under the replication lock; and report a purged data version without incorrectly identifying it as a delete marker ([`8d06424b1`](https://github.com/pgsty/silo/commit/8d06424b126b4ac640cd076a4585b66f2ec753a6), [`eb4f5e5b3`](https://github.com/pgsty/silo/commit/eb4f5e5b3178da42b8b5137acfded62c35f6e3b2), [`254b19ac0`](https://github.com/pgsty/silo/commit/254b19ac071ba0afc178c875aa1681bc9e9c07af), [`358ab38fb`](https://github.com/pgsty/silo/commit/358ab38fb0876d10420373d88af99a1413e65e93)).
- **Encrypted and federated copies:** preserve raw SSE-C replicas, logical multipart sizes, lock/tag revisions and key-rotation checksums; prevent new compressed SSE-C writes; bind federated CopyObject checksums, version and timestamps to the actual destination write.
- **Replication and configuration:** repair ordered tag deletion, marker purge/MRF recovery, resync counters and cancellation, bucket metadata convergence and CORS export/import. Prevent transport-only `aws-chunked` from being stored as object encoding.
- **Multipart discovery:** add durable, quorum-checked listing and preflight with global prefix, delimiter and pagination behavior. **Legacy remains the default.** Strict mode is enabled only through `MINIO_API_MULTIPART_LISTING=strict` after the documented upgrade and capacity checks ([#198](https://github.com/pgsty/silo/pull/198), [#213](https://github.com/pgsty/silo/pull/213)).

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/pgsty/silo/releases/tag/RELEASE.2026-09-16T00-00-00Z)


## RELEASE.2026-08-04T00-00-00Z.2 (2026-08-05)

Updated to upstream MinIO **RELEASE.2026-08-04T00-00-00Z**:

SILO 20260804 is a security, correctness, and release-engineering update to the `pgsty/minio` community fork. It completes the internode storage-containment work begun with CVE-2026-42600, stops request-controlled values from impersonating server-calculated S3/IAM policy conditions, restores streaming flush behavior, fixes several multipart and versioning edge cases, hardens notification configuration, moves the baseline to Go 1.26.5, and rebuilds the release pipeline to produce reproducible binaries and GPG-signed packages.

50 commits after the pre-2026-06-18 baseline (155 files, +9,241/-981). Reviewed against this tagged commit and verified on macOS ARM64 and Linux AMD64 with GitHub CI green on the released HEAD.

[**Full Release Notes**](https://silo.pgsty.com/blog/release/silo-20260804/)

### Highlights

- **Internode containment completed** — validates storage-REST bodies, storage Grid frames, and peer-S3 Grid requests at the storage boundary, closing the remaining path, volume, erasure-metadata, panic, and unbounded-allocation defects left after removing `ReadMultiple`.
- **S3/IAM decisions use effective values** — client input can no longer shadow internal condition values; request tags and existing-object tags are separated; `s3:signatureAge` is confined to verified presigned requests; `s3:versionid` follows the version the server actually acts on.
- **Bucket and object resources separated** — twelve sensitive bucket-level writes are no longer authorized through an object-only `bucket/*` pattern (documented compatibility switch available).
- **Multipart correctness** — full-object checksum completion works without per-part checksums where the protocol permits; zero-length checksums are preserved; duplicate part numbers are rejected instead of assembling duplicated data.
- **Streaming reliability restored** — `trackingResponseWriter` implements `Flush` correctly and records implicit HTTP 200, repairing `mcli watch`, bucket-notification listeners, and S3 Select keep-alives.
- **Notification hardening** — NATS/AMQP parser and migration keys are registered and round-trip; libpq parameters are quoted safely; invalid-key errors no longer echo secrets.
- **Reproducible, signed pipeline** — binaries drop the build-machine paths, packages install under the canonical systemd path, RPMs are GPG-signed, and the container entrypoint shuts down gracefully on every privilege path.

### Security Hardening

Four hardening areas, each with a full advisory:

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/pgsty/silo/releases/tag/RELEASE.2026-08-04T00-00-00Z)

## RELEASE.2026-06-18T00-00-00Z.2 (2026-06-19)

Updated to upstream MinIO **RELEASE.2026-06-18T00-00-00Z**:

### [RELEASE.2026-06-18T00-00-00Z](https://silo.pigsty.io/reference/release-note)

2026-06-18: https://github.com/pgsty/minio/releases/tag/RELEASE.2026-06-18T00-00-00Z

This release is a security and dependency-maintenance update for the `pgsty/minio` fork. It hardens LDAP STS throttling, completes S3 Select oversized-record enforcement, removes the obsolete `ReadMultiple` internode storage-REST API, upgrades the Go build baseline to `1.26.4`, and refreshes Go module dependencies to pick up additional third-party security fixes.

### Major Changes

- Remove the obsolete `ReadMultiple` storage-REST API: the legacy `/rmpl` internode endpoint is removed rather than patched in place, including its route, handler, client wrapper, storage interfaces, xlStorage methods, generated datatypes, and related metric. No production caller is expected after upstream multipart handling moved to `ReadParts`, but clusters should still run a consistent release during rolling upgrades.
- Complete S3 Select oversized-record enforcement: JSON Lines input now uses the bounded reader path, so oversized records are rejected consistently instead of bypassing limits on SIMD-capable CPUs. S3 Select stream errors now preserve the intended error code and wrap JSON parser failures as `JSONParsingError`.
- Harden LDAP STS rate-limit source bucketing: throttling is now keyed only by source IP, avoiding username-shared buckets that could be drained by one client to lock out a legitimate user. Trusted-proxy handling now resolves `X-Forwarded-For` from right to left, rejects catch-all trusted-proxy CIDRs, ignores RFC 7239 `Forwarded`, and documents the `X-Real-IP` deployment contract.
- Refresh the Go runtime and module baseline: release, hotfix, goreleaser, and old-CPU Docker builds now use `golang:1.26.4-alpine`; `go.mod` is updated to Go `1.26.4`; and dependencies are refreshed across NATS, Prometheus, Azure SDK, Apache Thrift, gRPC, OpenTelemetry, Google API/auth, Go `x/*`, and related transitive libraries.

### Direct Security Fixes

- [CVE-2026-42600](https://github.com/advisories/GHSA-xh8f-g2qw-gcm7): remove the obsolete `ReadMultiple` storage-REST API to close the legacy internode file-read path exposed through `/rmpl`.
- [CVE-2026-39414](https://github.com/advisories?query=CVE-2026-39414): complete oversized S3 Select record enforcement for JSON Lines inputs and preserve correct S3 Select error semantics.
- [CVE-2026-33419](https://github.com/advisories?query=CVE-2026-33419): further harden LDAP STS rate-limit accounting and trusted-proxy source-IP handling.

### Dependency Security Updates

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/pgsty/silo/releases/tag/RELEASE.2026-06-18T00-00-00Z)

## RELEASE.2026-04-17T00-00-00Z (2026-05-10)

- Initial release based on pgsty/minio (Silo) RELEASE.2026-04-17T00-00-00Z
- S3-compatible API on port 9000
- Web console via HA ingress on port 9001
- Configurable access key, secret key, data location

### Upstream MinIO RELEASE.2026-04-17T00-00-00Z

### [RELEASE.2026-04-17T00-00-00Z](https://silo.pigsty.io/reference/release-note#id16)

2026-04-17: https://github.com/pgsty/minio/releases/tag/RELEASE.2026-04-17T00-00-00Z

This release focuses on security hardening and compatibility tightening. It bundles fixes across OIDC, LDAP STS, S3 Select, replication metadata handling, unsigned-trailer flows, the Snowball upload path, and multiple dependency- and Go toolchain-related security issues, while also incorporating the LDAP TLS regression fix and a cleanup of community-fork documentation.

### Major Changes

- Tighten the identity-authentication flow: OIDC / WebIdentity now accepts only asymmetrically signed `ID Token` values backed by the IdP `JWKS`; symmetrically signed tokens such as `HS256` are no longer accepted. LDAP STS also now hides the distinction between unknown-user and bad-password failures to reduce username-enumeration risk.
- Update LDAP STS rate limiting: limits now apply to both source IP and normalized username, and successful requests no longer consume quota incorrectly. By default MinIO now uses only the socket peer address as the source and no longer trusts `X-Forwarded-For`, `X-Real-IP`, or `Forwarded`; to rate-limit by real client IP, configure `MINIO_IDENTITY_LDAP_STS_TRUSTED_PROXIES` explicitly.
- Make upload and write paths stricter: presigned query parameters can no longer be combined with `unsigned-trailer` `PUT` or multipart uploads. Snowball auto-extract now also performs full signature validation on the `unsigned-trailer` path and rejects anonymous or forged-signature requests.
- Prevent replication metadata spoofing: internal `X-Minio-Replication-*` headers attached to ordinary `PUT` / `COPY` requests are now rejected or ignored, and only trusted replication flows may write the related internal metadata.
- Clarify S3 Select error semantics: oversized CSV and line-delimited JSON records now return `OverMaxRecordSize` directly instead of the generic `InternalError`; clients or alerting rules that depend on the old error code should be adjusted.
- Upgrade the runtime and dependency baseline: fix the regression where `ldaps://` did not correctly apply TLS settings, replace `minio/pkg/v3` with `pgsty/minio-pkg/v3`, and pin several critical dependencies that are prone to breaking changes. The release also upgrades `go-jose`, `go.opentelemetry.io`, and Go `1.26.2` to unify the build and release baseline.
- Refresh documentation and security guidance: update `SECURITY.md`, `VULNERABILITY_REPORT.md`, `docs/sts/ldap.md`, and related documents, add a security advisory index, and switch upstream `minio/minio` references in the security guidance over to `pgsty/minio`.

### Fixed CVEs

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/pgsty/silo/releases/tag/RELEASE.2026-04-17T00-00-00Z)
