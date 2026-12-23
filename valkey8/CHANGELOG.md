<!-- markdownlint-disable -->
<!-- Changelog entries mirror upstream release notes verbatim; upstream formatting is intentionally preserved, so style rules are disabled for this file. -->

## 8.1.13.4 (2026-12-23)

- Runtime HA integration moved into the shared `ha_common.sh` module (`ha::apply_tz`, `ha::env_vars`, `ha::secret`, `ha::require`, `ha::export_options`; option export is loaded from `/run/ha.env` instead of rewriting scripts); the duplicated per-script blocks were removed.

## 8.1.13.3 (2026-12-23)

- Migrate to the Supervisor 2026.07 app-based mapping names (`app_config` / `all_app_configs` / `local_apps`) and pin `homeassistant: 2026.7.0`.

## 8.1.13.2 (2026-12-23)

- Build: shared `.templates/` scripts are copied via the named `templates` build context (`COPY --from=templates`) — no image content change.

## 8.1.13.1 (2026-12-21)

- Correct the AppArmor profile name to match the add-on slug.
- Document that the host port mapping and health check are fixed to 6379.
- Add `translations/en.yaml` (readable option labels in the Configuration tab).
- Fix broken `org.opencontainers.image.documentation` link (`blob/master`).

## 8.1.13 (2026-12-09)

Updated to upstream Valkey **8.1.13**:

Valkey 8.1.13  -  Released Wed 09 December 2026
-----------------------------------------------

Upgrade urgency SECURITY: This release includes security fixes we recommend you apply as soon as possible.

### Security Fixes
* CVE-2026-125939: Add a test for the script debugger use-after-free when the enabling client disconnects by @roshkhatri, @madolson (#5828)
* CVE-2026-125941: Fix a heap buffer overflow in the argument splitter on arguments over 4 GiB, reachable through FUNCTION RESTORE by @roshkhatri, @madolson (#5823)
* CVE-2026-125944: Fix Sentinel hello messages disclosing the primary's password and redirecting monitoring to an attacker address by @roshkhatri, @madolson (#5826)
* CVE-2026-125945: Fix Sentinel configuration injection through a newline in a hello hostname by @roshkhatri, @madolson (#5827)

### Bug Fixes
* Fix replicas and the AOF diverging from the primary when `SET` with `GET` uses an `IFEQ` comparison value spelled `GET` by @madolson (#5090)
* Redact user data from the crash log when `hide-user-data-from-log` is enabled and a module fails to handle an RDB load error by @YueTang-Vanessa (#2274)
* Fix the dual channel replication RDB channel not announcing itself at `replica-announce-ip`, which left a stale replica entry for Sentinel by @jdheyburn (#2846)
* Fix config rewrite producing negative values for unsigned memory configs by @enjoy-binbin (#3440)
* Replicas now retry PSYNC when the primary replies -BUSY instead of downgrading to legacy SYNC, which broke WAIT, PSYNC and FAILOVER by @enjoy-binbin (#4140)
* Fix wrong results or debug-build assertions in cluster mode when the server inspects keys outside the executing command's slot, such as WATCHed keys checked during EXEC by @nitaicaro (#4380)
* Fix `ValkeyModule_GetClusterNodeInfo` failing or reading out of bounds when given a node ID that is not null terminated by @deepakrn (#2933)
* Reject CLUSTER ADDSLOTS/DELSLOTS/ADDSLOTSRANGE/DELSLOTSRANGE/FLUSHSLOTS on replicas, preventing an assertion failure on a later CLUSTER REPLICATE by @enjoy-binbin (#4020)
* Fix dual-channel replication so a replica aborts and resyncs when the primary link breaks while it applies its local buffer, instead of reporting a successful sync on a dead link by @shohamazon (#5417)
* Fix an uninitialized memory read in `ValkeyModule_CloseKey` when a module changes the type of an open key through `ValkeyModule_Call` by @Baraa-Hasheesh (#5358)
* Fix a use-after-free that could crash a cluster node receiving a cluster bus forgotten-node extension in which the sender names itself by @roshkhatri (#4675)
* Fix cluster nodes adopting stale replica claims that form a replication cycle in their cluster view, which could trigger an assertion crash in builds with debug assertions by @Baraa-Hasheesh (#5452)
* Fix a possible assertion crash with IO threads when more data arrives for a client that has a partially received command and is pending close by @aradz44 (#3245)
* Fix `valkey-check-rdb` and server startup hanging forever on an RDB file truncated inside a module value by @Baraa-Hasheesh (#5476)
* Fix client-side caching keeping stale values after `SWAPDB` by sending an invalidation to all tracking clients by @cueon (#5690)
* Fix `BITFIELD` not being propagated to replicas and the AOF when `OVERFLOW FAIL` rejects every write but the key is created or grown by @xhon-pelushi (#5611)
* Fix incorrect `COMMANDLOG` metrics for commands executed inside scripts by @soloestoy (#2565)

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/valkey-io/valkey/releases/tag/8.1.13)


## 8.1.12 (2026-11-19)

Updated to upstream Valkey **8.1.12**:

Valkey 8.1.12  -  Released Wed 18 November 2026
-----------------------------------------------

Upgrade urgency SECURITY: This release includes security fixes we recommend you apply as soon as possible.

### Security Fixes
* CVE-2026-130822: Fix a use-after-free crash in client eviction when maxmemory-clients is enabled by @nadav-levanoni (#5435)

### Bug Fixes
* Fix a server crash when a key name of 2 GiB or more is sampled for eviction, and incorrect comparison of strings of 2 GiB or more by @madolson (#5133)
* Correct command metadata to describe the `ZINCRBY` increment and `ZINTER`/`ZINTERSTORE`/`ZUNION`/`ZUNIONSTORE` weights as doubles instead of integers by @sarthakaggarwal97 (#5210)
* Propagate `PFADD` elements applied before a corrupted-HLL INVALIDOBJ error so replicas and the AOF stay consistent with the primary by @madolson (#5128)
* Fix a server panic when a Lua script returns or raises an error table whose metatable has an `__index` metamethod that raises an error by @madolson (#5118)
* Mark the `RESTORE` and `RESTORE-ASKING` `IDLETIME` and `FREQ` options as mutually exclusive in command metadata by @sarthakaggarwal97 (#5212)
* Fix a memory leak when `server.register_function` named arguments are repeated in a different letter case by @madolson (#5120)
* Fix a server crash when a module never sets a postponed reply length; the leftover placeholder is now filled with an empty array by @madolson (#5159)
* Fix quadratic slowdown in `HRANDFIELD` and `SRANDMEMBER` with counts on collections whose elements differ only in letter case by @madolson (#5167)
* Fix a crash in a cluster replica whose primary was removed from the nodes table when another primary claims an unassigned slot by @madolson (#5184)
* Fix `SCRIPT KILL` and `FUNCTION KILL` not stopping Lua scripts that loop inside nested coroutines, and script timeouts not being detected when work is spread across coroutines by @madolson (#5108)
* Fix an out-of-bounds write in `PFADD` and `PFMERGE` on a corrupted sparse HyperLogLog ending in a truncated XZERO opcode by rejecting it as invalid by @madolson (#5124)
* Fix a server abort in `PFADD` and `PFMERGE` on short sparse HyperLogLogs when `hll-sparse-max-bytes` is set to 31 or less by @madolson (#5138)
* Fix a server crash in `SORT` and `SORT_RO` with `BY` or `GET` patterns when an element is 2 GiB or larger by @madolson (#5146)
* Fix `ValkeyModule_Calloc` and `ValkeyModule_TryCalloc` returning an undersized buffer when `nmemb * size` overflows by @madolson (#5155)
* Fix `ValkeyModule_CallReplyAttributeElement` always returning an error on RESP3 attribute replies by @madolson (#5157)
* Fix `EXEC` succeeding after a key that was already expired at `WATCH` time is overwritten, which can happen on replicas by @madolson (#5169)
* Correct expiry command metadata to show that `XX` can be combined with `GT` or `LT`, rather than all four conditions being mutually exclusive by @sarthakaggarwal97 (#5213)
* Fix `PFMERGE` with no source keys bypassing ACL key permissions and failing in `COMMAND GETKEYS`, and a crash in module commands whose keynum key spec starts past the last argument by @madolson (#5087)
* Fix a memory leak when a script or module command is refused by ACL while the ACL log is disabled with `acllog-max-len 0` by @madolson (#5162)
* Fix a crash on the first `FUNCTION LOAD` after startup when the shebang engine name contains a NUL byte by @madolson (#5115)

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/valkey-io/valkey/releases/tag/8.1.12)


## 8.1.11 (2026-10-27)

Updated to upstream Valkey **8.1.11**:

Valkey 8.1.11  -  Released Mon 26 October 2026
----------------------------------------------

Upgrade urgency SECURITY: This release includes security fixes we recommend you apply as soon as possible.

### Security Fixes
* GHSA-f4q9-j22m-xqq9: Fix a heap buffer overflow in cluster Pub/Sub message construction that could allow an authenticated client to potentially execute arbitrary code by publishing an oversized message by @roshkhatri (#5030)

### Bug Fixes
* Fix stream commands that mutate consumer-group or PEL state (`XGROUP`, `XSETID`, `XREADGROUP`, `XACK`, `XCLAIM`, `XAUTOCLAIM`) not triggering `WATCH` and client-side tracking invalidation by @Tarte12 (#3459)
* Fix a server crash when module timer callbacks or thread-safe contexts attempt writes while writes are paused by `CLIENT PAUSE WRITE` or `CLUSTER FAILOVER`; such module writes are now rejected by @smkher (#3645)
* Fix a server abort on a RESTORE payload declaring a string length that overflows the allocation size; such payloads are now rejected as bad data by @enjoy-binbin (#4733)
* Fix ZINTER/ZINTERSTORE returning input-order-dependent scores when a weighted term is 0*inf; a NaN weighted score now counts as 0, matching ZUNION by @leomurillo (#4997)
* Correct `ValkeyModule_FreeModuleUser`, `ValkeyModule_ACLAddLogEntry` and `ValkeyModule_ACLAddLogEntryByUserName` declarations to return int as implemented, fixing undefined behavior on targets with strict call signature checks by @rainsupreme (#4676)
* Fix a huge memory allocation when a command such as COMMAND GETKEYS EVAL declares a far larger key count than the arguments provided by @murphyjacob4 (#3598)
* Reject relative expire times in `SET`/`GETEX`, `RESTORE`, and the module `SetExpire` API that overflow when the current time is added, preventing negative expires that abort the server by @madolson (#4880)
* Fix a server crash when loading an ACL file containing a selector with an unmatched parenthesis by @magic-peach (#4214)
* Fix sorted set range commands with a negative LIMIT offset returning a wrong element on btree-encoded keys; negative offsets now return an empty result in both encodings by @xiaocj (#4637)
* Redact error reply text in server logs when `hide-user-data-from-log` is enabled, so keys and values no longer leak into logs via error messages by @zackcam (#4815)
* Fix cluster config saving to avoid publishing truncated `nodes.conf` files, losing the startup lock after the first save, and failing every save on SMB filesystems such as Azure Files; the lock now lives on a separate `nodes.conf.lock` file by @KewangZhili (#4489)
* Fix `LSET` on 64-bit builds silently modifying the wrong element for out-of-range indexes instead of returning an index out of range error by @charsyam (#4823)

**Full Changelog**: https://github.com/valkey-io/valkey/compare/8.1.10...8.1.11

[Full release notes](https://github.com/valkey-io/valkey/releases/tag/8.1.11)


## 8.1.10 (2026-09-01)

Updated to upstream Valkey **8.1.10**:

Valkey 8.1.10  -  Released Mon 31 August 2026
---------------------------------------------

Upgrade urgency SECURITY: This release includes security fixes we recommend you apply as soon as possible.

### Security Fixes
* GHSA-jcj7-v34w-v9vv: Fix a use-after-free in RDMA connection handling that could allow an authenticated client to crash the server using CLIENT KILL. Only affects servers built with USE_RDMA and configured with an RDMA listener (#4534)

### Bug Fixes
* Fix a double free when a module timer callback stops its own timer with `ValkeyModule_StopTimer` by @quanyeyang (#4211)
* RESET now clears the `CLIENT IMPORT-SOURCE` flag so reused pooled connections stop reading logically expired keys by @tjade273 (#3973)
* Fix AOF recovery of a truncated MULTI/EXEC block that could cause new writes to be lost after a subsequent restart by @chzhoo (#4342)
* Fix an ACL bypass where duplicate STORE/STOREDIST options in GEORADIUS commands escaped key write permission checks by @tjade273 (#3971)
* Fix a use-after-free crash when a cluster message of a module-registered type arrives after the module is unloaded by @enjoy-binbin (#4360)
* Fix out-of-bounds access when registering or receiving cluster module messages of type 255, which is now fully supported by @enjoy-binbin (#4410)
* Skip ACL permission checks when replaying the AOF, preventing silent data loss when users are restricted or disabled by @lukepalmer (#3984)
* Fix a client memory accounting leak that inflated `mem_clients_normal` on replicas after disconnecting from the primary by @enjoy-binbin (#4395)
* Always validate listpacks on RDB load and RESTORE to prevent deferred crashes; `sanitize-dump-payload` and the related ACL flags are now deprecated no-ops by @jjuleslasarte (#3721)
* Fix a stack overflow crash when retrying large TLS writes after an OpenSSL write error by @murphyjacob4 (#4307)
* Validate PUBLISH and MODULE cluster bus packet lengths, preventing a crash from forged packets with oversized payload lengths by @tjade273 (#3972)
* Reject crafted stream RESTORE/RDB payloads with inconsistent lengths or negative field counts that could crash the server by @madolson (#3922)
* Fix a use-after-free crash when serving multiple clients blocked on the same key if one is freed during processing by @quanyeyang (#4212)
* Fix CLUSTER SLOT-STATS ORDERBY sorting when slot statistics differ by more than 2^31 by @jzy1688 (#4459)

**Full Changelog**: https://github.com/valkey-io/valkey/compare/8.1.9...8.1.10

[Full release notes](https://github.com/valkey-io/valkey/releases/tag/8.1.10)

## 8.1.9 (2026-07-22)

Updated to upstream Valkey **8.1.9**:

Valkey 8.1.9  -  Released Tue 21 July 2026
------------------------------------------

Upgrade urgency SECURITY: This release includes security fixes we recommend you apply as soon as possible.

### Security Fixes
* CVE-2026-56684: Fix a use-after-free in TLS connection handling that could allow an authenticated client to achieve remote code execution using CLIENT KILL (#4234)
* CVE-2026-63639: Reject corrupt stream RDB files containing a shared NACK across consumers, which could allow remote code execution. Reported by @z0v3r1n and @lifip. (#4073)

### Bug Fixes
* Fix clients being left on the wrong database after module keyspace notifications from commands like `MOVE` and `COPY` by @enjoy-binbin (#4024)
* Fix an I/O thread job queue memory-ordering race that could trigger an assertion crash on ARM/aarch64 by @jjuleslasarte (#3878)
* Reject zipmap `RESTORE` payloads with overflowing length fields that could cause out-of-bounds access on 32-bit builds by @madolson (#3920)
* Reject NAN scores when loading listpack/ziplist-encoded sorted sets, preventing a crash from crafted `RESTORE` payloads by @madolson (#3921)
* Fix a startup crash when generating `INFO` output on 32-bit systems where `time_t` is 64-bit (e.g. Alpine time64) by @chenshi5012 (#3787)
* Fix `COMMAND INFO` in RESP3 to reply with an empty Array instead of a Set for commands without subcommands by @rickrams (#3939)
* Reject invalid characters in cluster AUX fields and `cluster-announce-ip` to prevent `nodes.conf` corruption and injection by @eifrah-aws (#3848)
* Fix `lua-enable-insecure-api` having no effect when enabled at startup via config file or command line by @enjoy-binbin (#3548)
* Increase the maximum process title length from 255 to 1024 characters to avoid truncation with long installation paths by @pkhartsk (#3843)

**Full Changelog**: https://github.com/valkey-io/valkey/compare/8.1.8...8.1.9

[Full release notes](https://github.com/valkey-io/valkey/releases/tag/8.1.9)

## 8.1.8 (2026-06-03)

Updated to upstream Valkey **8.1.8**:

Upgrade urgency HIGH: There is a critical bug that may affect a subset of users.

Bug fixes
=========
* Fix ZDIFF algorithm 2 memory leak on early exit (#3342)
* Strictly check CRLF when parsing querybuf (#2872)
* Fix incorrect memory overhead calculation for watched keys (#3359)
* Fix `valkey-cli --cluster del-node` for unreachable nodes (#3209)
* Fix race condition during async client freeing with IO threading enabled (#3458)
* Fix double free in stream consumer PEL loading with corrupt RDB data (#3498)
* Fixes server crash when RDMA benchmark clients disconnect (#3448)
* Fix misleading log "I/O error reading bulk count from PRIMARY: Success" (#3580)
* Handle NULL pointer in streamTrim listpack delta calculation (#3591)
* Fix Deferred Reply Placeholders in Active Deferred Buffers (#3578)
* Add NULL check in updateSSLPendingFlag (#3641)
* Fix heap-use-after-free in ACL LOAD when client free is deferred (#3800)
* Redacting customer information when hide_user_data_from_log is true in rdb.c, networking.c, debug.c and t_hash  (#3872)
* Fix use-after-free in VM_RegisterClusterMessageReceiver (#3846)
* Harden SENTINEL commands and config rewrite against control-character injection (#3847)
* Fix CLUSTER SLOTS crash when called from module timer callback (#2915)

**Full Changelog**: https://github.com/valkey-io/valkey/compare/8.1.7...8.1.8

[Full release notes](https://github.com/valkey-io/valkey/releases/tag/8.1.8)

## 8.1.7 (2026-05-12)

Updated to upstream Valkey **8.1.7**:

Upgrade urgency SECURITY: This release includes security fixes we recommend you
apply as soon as possible.

### Security fixes

* (CVE-2026-23479) Use-After-Free in unblock client flow
* (CVE-2026-25243) Invalid Memory Access in RESTORE command
* (CVE-2026-23631) Use-after-free when full sync occurs during a yielding Lua/function execution

[Full release notes](https://github.com/valkey-io/valkey/releases/tag/8.1.7)

## 8.1.6 (02-05-2026)

- Initial release based on Valkey 8.1.6 (Alpine)
- In-memory key-value data store, fully Redis-compatible
- Configurable persistence, memory limits, eviction policies
- Auto-updates pinned to major version 8.x via `major_version` field

### Upstream Valkey 8.1.6

### Valkey 8.1.6

Upgrade urgency SECURITY: This release includes security fixes we recommend you
apply as soon as possible.

### Security fixes
* (CVE-2026-21863) Remote DoS with malformed Valkey Cluster bus message
* (CVE-2025-67733) RESP Protocol Injection via Lua error_reply

### Bug fixes
* Restrict ttl from being negative and avoid crash in import-mode (#2944)
* Fix chained replica crash when doing dual channel replication (#2983)
* Fix used_memory_dataset underflow due to miscalculated used_memory_overhead (#3005)
* Fix crashing while MODULE UNLOAD when ACL rules reference a module command or subcommand (#3160)
* Fix server assert on ACL LOAD and resetchannels (#3182)
* Fix bug causing no response flush sometimes when IO threads are busy (#3205)

[Full release notes](https://github.com/valkey-io/valkey/releases/tag/8.1.6)
