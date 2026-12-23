<!-- markdownlint-disable -->
<!-- Changelog entries mirror upstream release notes verbatim; upstream formatting is intentionally preserved, so style rules are disabled for this file. -->

## 9.1.5.3 (2026-12-23)

- Runtime HA integration moved into the shared `ha_common.sh` module (`ha::apply_tz`, `ha::env_vars`, `ha::secret`, `ha::require`, `ha::export_options`; option export is loaded from `/run/ha.env` instead of rewriting scripts); the duplicated per-script blocks were removed.

## 9.1.5.2 (2026-12-23)

- Migrate to the Supervisor 2026.07 app-based mapping names (`app_config` / `all_app_configs` / `local_apps`) and pin `homeassistant: 2026.7.0`.

## 9.1.5.1 (2026-12-23)

- Build: shared `.templates/` scripts are copied via the named `templates` build context (`COPY --from=templates`) — no image content change.

## 9.1.5 (2026-12-22)

Updated to upstream Valkey **9.1.5**:

Valkey 9.1.5  -  Released Wed 09 December 2026
----------------------------------------------

Upgrade urgency SECURITY: This release includes security fixes we recommend you apply as soon as possible.

### Security Fixes
* CVE-2026-125939: Add a test for the script debugger use-after-free when the enabling client disconnects by @roshkhatri, @madolson (#5828)
* CVE-2026-125940: Fix a use-after-free when RESTORE loads a hash with a duplicate expired field by @roshkhatri, @madolson (#5822)
* CVE-2026-125941: Fix a heap buffer overflow in the argument splitter on arguments over 4 GiB, reachable through FUNCTION RESTORE by @roshkhatri, @madolson (#5823)
* CVE-2026-125943: Fix a heap buffer overflow in the script debugger's print command after a failed eval by @roshkhatri, @madolson (#5825)
* CVE-2026-125944: Fix Sentinel hello messages disclosing the primary's password and redirecting monitoring to an attacker address by @roshkhatri, @madolson (#5826)
* CVE-2026-125945: Fix Sentinel configuration injection through a newline in a hello hostname by @roshkhatri, @madolson (#5827)
* CVE-2026-125946: Fix an integer overflow in the HSETEX field count that leaks memory and corrupts the propagation vector by @roshkhatri, @madolson (#5821)
* CVE-2026-125947: Fix a use-after-free of the running Lua state when a function calls CLUSTER REPLICATE NO ONE by @roshkhatri, @madolson (#5824)

### Bug Fixes
* Fix replicas and the AOF diverging from the primary when `SET` with `GET` uses an `IFEQ` comparison value spelled `GET` by @madolson (#5090)
* Fix a replica crash with `repl-diskless-load swapdb` when it full syncs while its primary is importing a slot via `CLUSTER MIGRATESLOTS` by @madolson (#5143)
* Replicas now retry PSYNC when the primary replies -BUSY instead of downgrading to legacy SYNC, which broke WAIT, PSYNC and FAILOVER by @enjoy-binbin (#4140)
* Fix wrong results or debug-build assertions in cluster mode when the server inspects keys outside the executing command's slot, such as WATCHed keys checked during EXEC by @nitaicaro (#4380)
* Fix `ValkeyModule_GetClusterNodeInfo` failing the lookup or reading out of bounds when the node ID is not null terminated by @deepakrn (#2933)
* Fix a server crash when a module blocks a client on keys outside the command's slot in cluster mode; the call is now rejected with an error by @enjoy-binbin (#4541)
* Fix `HINCRBY` on hashes with expiring fields propagating rounded large integers on platforms with 53-bit `long double`, such as Apple ARM64 by @imasahiro (#5511)
* Fix a replica keeping the old primary's dataset without resyncing when its primary changes while it loads a disk-based full sync by @madolson (#5144)
* Reject CLUSTER ADDSLOTS/DELSLOTS/ADDSLOTSRANGE/DELSLOTSRANGE/FLUSHSLOTS on replicas, preventing an assertion failure on a later CLUSTER REPLICATE by @enjoy-binbin (#4020)
* Fix `MSETEX` in cluster mode skipping `MOVED` and `CROSSSLOT` checks and its writes not being forwarded during atomic slot migration by @bhuvanprakash (#4951)
* Fix a double mutex unlock, which is undefined behavior, when reducing the number of IO threads at runtime by @sarthakaggarwal97 (#5366)
* Fix dual-channel replication so a replica aborts and resyncs when the primary link breaks while it applies its local buffer, instead of reporting a successful sync on a dead link by @shohamazon (#5417)

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/valkey-io/valkey/releases/tag/9.1.5)


## 9.2.2 (2026-12-09)

Updated to upstream Valkey **9.2.2**:

Valkey 9.2.2  -  Released Wed 09 December 2026
----------------------------------------------

Upgrade urgency SECURITY: This release includes security fixes we recommend you apply as soon as possible.

### Security Fixes
* CVE-2026-125939: Add a test for the script debugger use-after-free when the enabling client disconnects by @roshkhatri, @madolson (#5828)
* CVE-2026-125940: Fix a use-after-free when RESTORE loads a hash with a duplicate expired field by @roshkhatri, @madolson (#5822)
* CVE-2026-125941: Fix a heap buffer overflow in the argument splitter on arguments over 4 GiB, reachable through FUNCTION RESTORE by @roshkhatri, @madolson (#5823)
* CVE-2026-125943: Fix a heap buffer overflow in the script debugger's print command after a failed eval by @roshkhatri, @madolson (#5825)
* CVE-2026-125944: Fix Sentinel hello messages disclosing the primary's password and redirecting monitoring to an attacker address by @roshkhatri, @madolson (#5826)
* CVE-2026-125945: Fix Sentinel configuration injection through a newline in a hello hostname by @roshkhatri, @madolson (#5827)
* CVE-2026-125946: Fix an integer overflow in the HSETEX field count that leaks memory and corrupts the propagation vector by @roshkhatri, @madolson (#5821)
* CVE-2026-125947: Fix a use-after-free of the running Lua state when a function calls CLUSTER REPLICATE NO ONE by @roshkhatri, @madolson (#5824)

### Bug Fixes
* Fix replicas and the AOF diverging from the primary when `SET ... GET` uses an `IFEQ`/`IFNE` comparison value spelled `GET` by @madolson (#5090)
* Fix a replica crash with `repl-diskless-load swapdb` when it full syncs while its primary is importing a slot via `CLUSTER MIGRATESLOTS` by @madolson (#5143)
* Fix `ValkeyModule_GetClusterNodeInfo` failing the lookup or reading out of bounds when the node ID is not null terminated by @deepakrn (#2933)
* Fix a server crash when a module blocks a client on keys outside the command's slot in cluster mode; the call is now rejected with an error by @enjoy-binbin (#4541)
* Fix `HINCRBY` on hashes with expiring fields propagating rounded large integers on platforms with 53-bit `long double`, such as Apple ARM64 by @imasahiro (#5511)
* Fix a server crash during a forkless save when a command inside `EXEC` writes a key `EXEC` could not predict, such as after a `SWAPDB` by @madolson (#5113)
* Fix a replica keeping the old primary's dataset without resyncing when its primary changes while it loads a disk-based full sync by @madolson (#5144)
* Fix `EXEC` without conditions failing with `NOPERM` when the connection's pre-transaction database is not permitted by the user's ACL by @madolson (#4889)
* Fix an active defrag crash when a pending `SUBSCRIBE`/`UNSUBSCRIBE` reply references a pubsub channel, and restore defrag of channel names by @yechielmer2 (#4971)
* Fix `valkey-check-rdb` and server startup hanging forever on an RDB file truncated inside a module value by @Baraa-Hasheesh (#5476)
* Fix hot-key tracking not counting `DEL`/`UNLINK` on missing or logically expired keys by @enjoy-binbin (#5079)
* Fix `SCRIPT DEBUG` putting every client's scripts under the Lua debugger, which let one client step through and run commands in another client's script by @yanamolo (#5596)
* Fix the script debugger reporting a wrong `maxlen` value on 32-bit builds by @yanamolo (#5684)

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/valkey-io/valkey/releases/tag/9.2.2)


## 9.2.1 (2026-11-26)

Updated to upstream Valkey **9.2.1**:

Valkey 9.2.1  -  Released Wed 25 November 2026
----------------------------------------------

Upgrade urgency MODERATE: Program an upgrade of the server, but it's not urgent.

### Bug Fixes
* Restore pre-9.2 TLS loading so the server no longer refuses to start or apply TLS configuration when a loaded certificate, such as an expired root left in a `tls-ca-cert-file` bundle, is outside its validity period by @madolson (#5550)
* Fix a server crash when `PHGET` reads a large path hash while a forkless save is running by @madolson (#5112)
* Fix a double mutex unlock, which is undefined behavior, when reducing the number of IO threads at runtime by @sarthakaggarwal97 (#5366)
* Fix dual-channel replication so a replica aborts and resyncs when the primary link breaks while it applies its local buffer, instead of reporting a successful sync on a dead link by @shohamazon (#5417)
* Fix IO threads resending already-written data to a client that is being closed, which could make a replica dropped for exceeding `client-output-buffer-limit` fail with a protocol error by @dgershko (#5468)
* Fix `COMMAND GETKEYS EXEC` returning wrong keys and possibly crashing the server when given more than 256 conditions by @madolson (#4712)
* Fix an uninitialized memory read in `ValkeyModule_CloseKey` when a module changes the type of an open key through `ValkeyModule_Call` by @Baraa-Hasheesh (#5358)
* Fix a use-after-free that could crash a cluster node receiving a cluster bus forgotten-node extension in which the sender names itself by @roshkhatri (#4675)
* Fix cluster nodes adopting stale replica claims that form a replication cycle in their cluster view, which could trigger an assertion crash in builds with debug assertions by @Baraa-Hasheesh (#5452)
* Fix a possible assertion crash with IO threads when more data arrives for a client that has a partially received command and is pending close by @aradz44 (#3245)

**Full Changelog**: https://github.com/valkey-io/valkey/compare/9.2.0...9.2.1

[Full release notes](https://github.com/valkey-io/valkey/releases/tag/9.2.1)


## 9.2.0 (2026-11-19)

Updated to upstream Valkey **9.2.0**:

Valkey 9.2.0 GA  -  Released Wed 18 November 2026
-------------------------------------------------

Upgrade urgency LOW: This is the first stable release of Valkey 9.2.

### Behavior Changes
* `ZRANGEBYSCORE`, `ZREVRANGEBYSCORE`, `ZCOUNT`, and `ZRANGESTORE` now reject a bare `(` or an empty string as a score bound instead of silently treating it as 0 by @AlisinaDevelo (#4054)
* Path Hash deletion commands now remove the key when the last path is deleted, following the Hash key lifecycle and emitting a generic del event by @yangbodong22011 (#5068)
* Active expiration of keys and hash fields now increments the dirty counter, so save points (and thus BGSAVE) may trigger more often by @enjoy-binbin (#3118)

### New Features and Enhanced Behavior
* Add new `DELEX` command to conditionally delete a string key when its value matches (`IFEQ`) or differs from (`IFNE`) a given value by @lightsigma96 (#4607)
* Add Zstd as a streaming compression codec for RDB persistence and replication, offering better compression ratios than LZ4 by @sarthakaggarwal97 (#3798)
* Support streaming-compressed RDB preambles in AOF bases, so compressed full-sync RDB files can be reused directly as AOF bases by @sarthakaggarwal97 (#4754)
* `ACL GENPASS` and the hash function seed draw randomness from the configured OpenSSL 3 provider when built with TLS, supporting deployments that require a validated crypto module by @MarkAtwood (#4339)
* Support forkless full synchronization to replicas, serving disk and diskless full syncs from a background-thread snapshot without forking by @nitaicaro (#4797)
* Add ACL DIGEST command that returns a fingerprint of the ACL rules currently in effect, useful to verify what ACL LOAD applied by @melancholictheory (#4446)
* Add forkless RDB snapshots, opt-in via the new `forkless-infrastructure-enabled` and `bgsave-default-method` configs, with new INFO persistence fields reporting the save method and progress by @JimB123 (#4460)
* Add the `XACKDEL` and `XDELEX` stream commands with `KEEPREF`, `DELREF` and `ACKED` modes to acknowledge and delete messages once consumer groups no longer need them by @nickiaq (#4629)
* Support a secondary server certificate via `tls-alt-cert-file`, `tls-alt-key-file` and `tls-alt-key-file-pass`, e.g. a post-quantum certificate alongside RSA, with matching INFO TLS fields by @pkhartsk (#3717)
* Add ACL roles: named, reusable sets of ACL selectors managed with `ACL SETROLE`/`DELROLE`/`GETROLE`/`ROLES` and assigned to users with `role:<name>`, in commands, the ACL file and valkey.conf by @yang-z-o (#3967)
* Add a `maxmemory-scripts` config to limit memory used by cached `EVAL` scripts, and mark `SCRIPT LOAD` as DENYOOM so it respects the global maxmemory limit by @enjoy-binbin (#866)
* Add Path Hash, a new radix-tree-backed data type with `PH*` commands for exact lookup, longest-prefix matching, and prefix traversal over binary-safe paths by @yangbodong22011 (#4506)
* Support whole-stream LZ4 compression of RDB files via the new `rdbcompression lz4` option; the default per-string LZF behavior is unchanged by @sarthakaggarwal97 (#3531)
* Add server-side hot key detection with new `HOTKEYS GET`/`RESET` commands, enabled by setting `hotkeys-top-k` by @alon-arenberg (#3708)
* Add optional replication throttling (`repl-throttling-enabled`) that slows client writes when a replica falls behind, avoiding disconnects and full syncs by @harrylin98 (#4356)

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/valkey-io/valkey/releases/tag/9.2.0)


## 9.1.3 (2026-10-27)

Updated to upstream Valkey **9.1.3**:

Valkey 9.1.3  -  Released Mon 26 October 2026
---------------------------------------------

Upgrade urgency SECURITY: This release includes security fixes we recommend you apply as soon as possible.

### Security Fixes
* GHSA-f4q9-j22m-xqq9: Fix a heap buffer overflow in cluster Pub/Sub message construction that could allow an authenticated client to potentially execute arbitrary code by publishing an oversized message by @roshkhatri (#5030)

### Bug Fixes
* Fix stream commands that mutate consumer-group or PEL state (`XGROUP`, `XSETID`, `XREADGROUP`, `XACK`, `XCLAIM`, `XAUTOCLAIM`) not triggering `WATCH` and client-side tracking invalidation by @Tarte12 (#3459)
* Reject module write commands while the server is paused for writes, preventing a crash from module timer callbacks during `CLIENT PAUSE WRITE` or `CLUSTER FAILOVER` by @smkher (#3645)
* Fix event loop busy-spinning on virtual machines by not using raw TSC for the monotonic clock when the kernel clocksource is not tsc by @quanyeyang (#4707)
* Fix a crash in `ValkeyModule_HashHasStringRef` on a missing or expired field and correct wrong return values in the hash stringRef module APIs by @ShubhamTaple (#4504)
* Fix a server abort on a RESTORE payload declaring a string length that overflows the allocation size; such payloads are now rejected as bad data by @enjoy-binbin (#4733)
* Fix ZINTER/ZINTERSTORE returning input-order-dependent scores when a weighted term is 0*inf; a NaN weighted score now counts as 0, matching ZUNION by @leomurillo (#4997)
* Clear a stale primary-failure gossip flag on replicas so later failovers don't incorrectly skip the election delay by @charsyam (#4533)
* Correct `ValkeyModule_FreeModuleUser`, `ValkeyModule_ACLAddLogEntry` and `ValkeyModule_ACLAddLogEntryByUserName` declarations to return int as implemented, fixing undefined behavior on targets with strict call signature checks by @rainsupreme (#4676)
* valkey-check-aof now recognizes RDB base files with the `VALKEY` signature instead of misreporting a valid multipart AOF as invalid by @sarthakaggarwal97 (#4739)
* Fix module commands that access undeclared keys in other slots reading or writing the wrong slot in cluster mode, and aborting in debug builds by @patrickswedish (#4424)
* Reject relative expire times in `SET`/`GETEX`, `RESTORE`, and `ValkeyModule_SetExpire` that overflow when added to the current time, preventing server aborts from negative expires by @madolson (#4880)
* `HDEL`, `HGETDEL`, `HPERSIST`, and `HEXPIRE` no longer propagate fields they treat as expired, preventing replica and AOF-reload divergence by @xdk-amz (#4772)
* Fix a server crash when loading an ACL file containing a selector with an unmatched parenthesis by @magic-peach (#4214)
* Fix a segfault on Alpine/musl when Lua is built as a module, caused by a symbol clash on an internal clock function by @mohammedgqudah (#4270)
* `COPY` of a hash now includes expired-but-unreaped fields so their deletion is propagated and replicas stay in sync by @pirate329 (#4939)
* Restore acceptance of hexadecimal float sorted set scores (such as `0x10`), keeping replication and AOF replay compatible with Valkey 9.0 by @quanyeyang (#4875)
* Sorted set range commands with a negative `LIMIT` offset now return an empty result instead of a spurious element on btree-encoded keys by @xiaocj (#4637)

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/valkey-io/valkey/releases/tag/9.1.3)


## 9.0.6 (2026-09-01)

Updated to upstream Valkey **9.0.6**:

Valkey 9.0.6  -  Released Tue 01 September 2026
-----------------------------------------------

Upgrade urgency SECURITY: This release includes security fixes we recommend you apply as soon as possible.

### Security Fixes
* GHSA-jcj7-v34w-v9vv: Fix a use-after-free in RDMA connection handling that could allow an authenticated client to crash the server using CLIENT KILL. Only affects servers built with USE_RDMA and configured with an RDMA listener (#4534)

### Bug Fixes
* Fix crashes, assertion failures, and hangs when using RDMA together with IO threads by @quanyeyang (#3335)
* Fix a double free when a module timer callback stops its own timer with ValkeyModule_StopTimer by @quanyeyang (#4211)
* Fix torn RESP3 push frames when a client publishes a large message to a channel it is also subscribed to by @quanyeyang (#4253)
* RESET now clears CLIENT IMPORT-SOURCE state so reused pooled connections regain normal key expiration semantics by @tjade273 (#3973)
* Truncated AOF files now discard an incomplete MULTI block entirely, preventing loss of later writes after another restart by @chzhoo (#4342)
* Fix an ACL bypass in GEORADIUS and GEORADIUSBYMEMBER where duplicate STORE options checked only the first destination key by @tjade273 (#3971)
* Fix a use-after-free crash when a cluster message arrives for a message type registered by an unloaded module by @enjoy-binbin (#4360)
* Always deep-validate payloads on RDB load and RESTORE, preventing deferred assertion crashes; sanitize-dump-payload is now a deprecated no-op by @jjuleslasarte (#3721)
* Fix out-of-bounds memory access when registering or receiving cluster module messages of type 255, which is now a valid type by @enjoy-binbin (#4410)
* AOF loading no longer applies ACL checks, preventing silent data loss when replaying commands with a disabled default user by @lukepalmer (#3984)
* Fix a client memory accounting leak that inflated the mem_clients_normal INFO field on replicas after primary disconnects by @enjoy-binbin (#4395)
* Fix a permanent client hang when a blocking command such as BLPOP is pipelined with a partially received next command by @foobar (#4531)
* HGETEX now requires write permission on the key, so read-only ACL users can no longer change field TTLs or delete fields by @ranshid (#4576)
* Compare the full TLS certificate CN when authenticating, so an embedded NUL cannot impersonate a truncated ACL username by @madolson (#4577)
* Restore read performance with IO threads on TCP/TLS by applying extra read-completion handling only to RDMA connections by @quanyeyang (#4414)
* Restore write performance with IO threads on TCP/TLS by limiting post-write safety checks to RDMA connections by @quanyeyang (#4452)
* Fix atomic slot migration protocol errors with IO threads by not offloading export connection writes while snapshotting by @satheeshaGowda (#4104)
* Reject invalid slot import ranges when loading an RDB, preventing corrupted files from creating bad migration state by @enjoy-binbin (#4229)
* Reject RDB slot-import records with an invalid job name length, fixing an out-of-bounds read during startup by @quanyeyang (#4210)
* Fix a crash when COPY ends with a bare DB token during slot migration, and block cross-DB COPY regardless of option order by @madolson (#4301)
* HPERSIST, HTTL, HPTTL, HEXPIRETIME, and HPEXPIRETIME now return a syntax error when the FIELDS keyword is missing by @cjx-zar (#4300)

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/valkey-io/valkey/releases/tag/9.0.6)

## 9.1.1 (2026-07-22)

Updated to upstream Valkey **9.1.1**:

Valkey 9.1.1  -  Released Tue 21 July 2026
------------------------------------------

Upgrade urgency SECURITY: This release includes security fixes we recommend you apply as soon as possible.

### Security Fixes
* CVE-2026-56684: Fix a use-after-free in TLS connection handling that could allow an authenticated client to achieve remote code execution using CLIENT KILL (#4234)
* CVE-2026-63639: Reject corrupt stream RDB files containing a shared NACK across consumers, which could allow remote code execution. Reported by @z0v3r1n and @lifip. (#4073)

### Bug Fixes
* Omit the implicit `alldbs` ACL rule from `ACL LIST`, `ACL SAVE` and `CONFIG REWRITE` so older versions can parse the output by @dvkashapov (#3964)
* Improve throughput when IO threads are enabled by offloading object deallocation from the main thread by @roshkhatri (#3938)
* Fix use-after-free crash when `ACL LOAD` removes a user whose authenticated client has its close deferred by @ranshid (#3800)
* Enforce `db=` ACL permissions on every DB clause of `COPY`, closing a bypass with `REPLACE` or repeated DB tokens by @enjoy-binbin (#3801)
* Enforce database-level ACLs for `CLUSTER FLUSHSLOT`, which removes keys from all databases by @enjoy-binbin (#3806)
* Fix use-after-free in the module API when unregistering the first registered cluster message receiver by @eifrah-aws (#3846)
* Fix `HRANDFIELD` with a positive count looping forever when non-expired fields are fewer than the requested count by @cjx-zar (#4047)
* Fix clients left on the wrong database after module keyspace notifications for `MOVE` and `COPY` by @enjoy-binbin (#4024)
* Fix Sentinel crash during coordinated failover when the command link to the old primary disconnects by @lukepalmer (#4068)
* Fix crash when active hash field expiration leaves a single-entry expiry bucket whose last field is later removed by @ranshid (#3950)
* Fix assertion in `HEXPIRE`, `HGETDEL` and `HPERSIST` when a module blocks the client in a keyspace notification callback by @enjoy-binbin (#3743)
* Fix undefined behavior in the failover delay calculation when `cluster-node-timeout` is below 30 milliseconds by @enjoy-binbin (#3941)
* Reject zipmap RESTORE/RDB payloads with overflowing length fields that could cause out-of-bounds access on 32-bit builds by @madolson (#3920)
* Reject NAN scores in listpack and ziplist encoded sorted sets on RDB/RESTORE load, preventing a crash on skiplist conversion by @madolson (#3921)
* Fix corrupted replies (dropped leading bytes) caused by a reply buffer race when IO threads are enabled by @nanyan0312 (#4060)
* Fix startup crash on 32-bit systems where time_t is 64-bit (such as Alpine 3.23) when generating `INFO` output by @chenshi5012 (#3787)
* `HGETDEL` now returns a syntax error when the `FIELDS` keyword is missing or misplaced by @lcxn123 (#4049)
* `COMMAND INFO` in RESP3 now returns the subcommands field as an array instead of a set for commands without subcommands by @rickrams (#3939)
* Send the replica version on the dual-channel RDB connection so full syncs with newer encodings like hash field TTLs succeed by @hpatro (#4105)
* Fix duplicate failure handling and an invalid reply sequence in cluster slot migration by @chx9 (#3723)
* Reject control characters in `SENTINEL SET` values to prevent config-file injection via Sentinel config rewrite by @eifrah-aws (#3847)

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/valkey-io/valkey/releases/tag/9.1.1)

## 9.1.0 (2026-05-24)

Updated to upstream Valkey **9.1.0**:

Upgrade urgency LOW: This is the first stable release of Valkey 9.1.

### Security fixes

* (CVE-2026-23479) Use-After-Free in unblock client flow
* (CVE-2026-25243) Invalid Memory Access in RESTORE command
* (CVE-2026-23631) Use-after-free when full sync occurs during a yielding Lua/function execution

### New Features and enhanced behavior
* Add cluster bus network traffic usage metric in bytes by @hpatro (#3396)
* Reduce latency spikes during rehashing via incremental page release by @chzhoo (#3481)

### Bug Fixes
* Fix(syncio): Set errno on EOF in syncRead and propagate to conn->last by @abmathur-ie (#3580)
* Fix GEOSEARCH BYPOLYGON leak on invalid COUNT by @bandalgomsu (#3568)
* Handle NULL pointer in streamTrim listpack delta calculation by @smkher (#3591)
* Fixes server crash when RDMA benchmark clients disconnect by @quanyeyang (#3448)
* Fix the memory leak in valkey-benchmark by @nmvk (#3643)

See also the release notes for 9.1.0-rc1 and 9.1.0-rc2.

[Full release notes](https://github.com/valkey-io/valkey/releases/tag/9.1.0)

## 9.0.4 (2026-05-12)

Updated to upstream Valkey **9.0.4**:

Upgrade urgency SECURITY: This release includes security fixes we recommend you
apply as soon as possible.

### Security fixes

* (CVE-2026-23479) Use-After-Free in unblock client flow
* (CVE-2026-25243) Invalid Memory Access in RESTORE command
* (CVE-2026-23631) Use-after-free when full sync occurs during a yielding Lua/function execution

[Full release notes](https://github.com/valkey-io/valkey/releases/tag/9.0.4)

## 9.0.3 (02-05-2026)

- Initial release based on Valkey 9.0.3 (Alpine)
- In-memory key-value data store, fully Redis-compatible
- Configurable persistence, memory limits, eviction policies
- Auto-updates pinned to major version 9.x via `major_version` field

### Upstream Valkey 9.0.3

### Valkey 9.0.3

Upgrade urgency SECURITY: This release includes security fixes we recommend you
apply as soon as possible.

### Security fixes

* (CVE-2025-67733) RESP Protocol Injection via Lua error_reply
* (CVE-2026-21863) Remote DoS with malformed Valkey Cluster bus message
* (CVE-2026-27623) Reset request type after handling empty requests

### Bug fixes

* Avoids crash during MODULE UNLOAD when ACL rules reference a module command and subcommand (#3160)
* Fix server assert on ACL LOAD when current user loses permission to channels (#3182)
* Fix bug causing no response flush sometimes when IO threads are busy (#3205)

[Full release notes](https://github.com/valkey-io/valkey/releases/tag/9.0.3)
