# Public image observations

For an existing installation, read the [application update and recovery guides](../README.md#installing-or-updating). Match your image digest, platform, saved settings and storage to the evidence. A passing fixture alone cannot establish that the next image is safe for your data.

## Proposed image upgrades

On December 16, the [native proposal test](https://github.com/wgross19/aio-fleet/actions/runs/49746806294) built five platform images at the linked commits. The table counts each starting image and CPU once. **Twelve replacements began with working applications. Three ARM64 cases tested recovery after a startup failure.** The version links identify test sources. Verify a released image and a matching storage backup before upgrading.

| App and tested source                                                                                        | Native jobs                                                                                                                                                                           | Starting images                                                             | Result                                                                                                                           |
| ------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| FastCRW [v0.56.2](https://github.com/wgross19/fastcrw-aio/commit/423f436897419569451a82e39c0a3355fd973564)   | [AMD64](https://github.com/wgross19/aio-fleet/actions/runs/49746806294/job/153252805459)                                                                                              | `v0.37.2-aio.1`, `v0.39.1-aio.1` and the November v0.49.3 image             | All three upgraded. The tests also copied anonymous volumes and verified rollback.                                               |
| GBrain [v0.60.849.0](https://github.com/wgross19/gbrain-aio/commit/206f892464e3c1e3586f2d198d9c256513098958) | [AMD64](https://github.com/wgross19/aio-fleet/actions/runs/49746806294/job/153252805390) and [ARM64](https://github.com/wgross19/aio-fleet/actions/runs/49746806294/job/153252805472) | `v0.60.607.0-aio.1`, `v0.60.764.0-aio.1` and the November v0.60.784.0 image | Five upgrades. The oldest ARM64 image could run PostgreSQL but failed HTTPS. The replacement recovered the seeded data.          |
| Honcho [v3.8.0](https://github.com/wgross19/honcho-aio/commit/d0bdbcbd1707cf11f2be782341b57cf054a853fd)      | [AMD64](https://github.com/wgross19/aio-fleet/actions/runs/49746806294/job/153252805371) and [ARM64](https://github.com/wgross19/aio-fleet/actions/runs/49746806294/job/153252805275) | `v3.1.0-aio.1`, `v3.3.0-aio.1` and `v3.3.0-aio.2`                           | Four upgrades. Both ARM64 `aio.1` builds failed to start. For each recovery, the working `v3.3.0-aio.2` image supplied the data. |

The three older ARM64 images are unsuitable rollback targets on that CPU. The Honcho recoveries cannot demonstrate a migration from data created by either broken binary. See [choosing a recovery image](https://github.com/wgross19/honcho-aio/blob/main/docs/upgrading.md#choosing-a-recovery-image). With an early GBrain template, [check the registered source ID](https://github.com/wgross19/gbrain-aio/blob/main/docs/upgrading.md#early-source-names) separately. A working path alone cannot verify ownership.

The GBrain and Honcho jobs also restored populated copies and checked writes after restart using a local test provider. An [independent run with earlier wrapper revisions](https://github.com/wgross19/aio-fleet/actions/runs/49746559480) covered the same starting images. The two runs overlap. Neither updates a user's installation or tests Unraid Docker Manager on a live server.

## Native upgrade trial

The [December 16 trial](https://github.com/wgross19/aio-fleet/actions/runs/49702428988) used five native builds on disposable GitHub runners. Each platform job downloaded the corresponding build artifact and verified its identity before replacement. The thirteen combinations below count each **starting image and CPU** once. Eleven started from a working image. The other two exercised recovery after a known failure.

| App and candidate source                                                                                   | CPU and job                                                                              | Starting images                                                                | Result                                                                                                                                                     |
| ---------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| FastCRW [cff4f8d](https://github.com/wgross19/fastcrw-aio/commit/cff4f8d6bda8dcf78e609f50ec6f09feb91d8011) | [AMD64](https://github.com/wgross19/aio-fleet/actions/runs/49702428988/job/153105818726) | `v0.37.2-aio.1`, `v0.39.1-aio.1` and the November v0.49.3 shipment             | Three replacements. Separate anonymous-volume copies and rollback checks passed for all three.                                                             |
| GBrain [37319e9](https://github.com/wgross19/gbrain-aio/commit/37319e9f87f172fed1b14826dd6de0de178db9e8)   | [AMD64](https://github.com/wgross19/aio-fleet/actions/runs/49702428988/job/153105818808) | `v0.60.607.0-aio.1`, `v0.60.764.0-aio.1` and the November v0.60.784.0 shipment | All three retained database and document markers, including new writes after recreation.                                                                   |
| GBrain [37319e9](https://github.com/wgross19/gbrain-aio/commit/37319e9f87f172fed1b14826dd6de0de178db9e8)   | [ARM64](https://github.com/wgross19/aio-fleet/actions/runs/49702428988/job/153105818810) | Same three GBrain images                                                       | Two normal replacements. The oldest image started PostgreSQL but failed HTTPS. The candidate recovered the seeded storage and served HTTPS.                |
| Honcho [d9cdc94](https://github.com/wgross19/honcho-aio/commit/d9cdc943979421567f317d0c284e985e2763e4d4)   | [AMD64](https://github.com/wgross19/aio-fleet/actions/runs/49702428988/job/153105819003) | `v3.3.0-aio.1` and `v3.3.0-aio.2`                                              | Two replacements. Existing and new messages were readable after recreation.                                                                                |
| Honcho [d9cdc94](https://github.com/wgross19/honcho-aio/commit/d9cdc943979421567f317d0c284e985e2763e4d4)   | [ARM64](https://github.com/wgross19/aio-fleet/actions/runs/49702428988/job/153105818755) | Same two Honcho images                                                         | Normal replacement from `aio.2`. The `aio.1` binary could not boot. The recovery case used data created by `aio.2` before reproducing the `aio.1` failure. |

[The November records](https://github.com/wgross19/aio-fleet/blob/main/docs/legacy-channels.json) identify the two additional shipments by digest. Do not count a recovery as a successful startup of the failed binary. In particular, the Honcho ARM64 test could not establish migration of data created by `aio.1` on that platform.

These results apply to the trial images. A later release must establish its own digests, qualification and distribution. The trial did not use a user's live Unraid container or prove that Docker Manager rewrites saved templates. Keep the original image and a matching, independently restorable data backup.

## December 16 follow-up

- [FastCRW saved settings](https://github.com/wgross19/aio-fleet/actions/runs/49691916235) covered five XML revisions in two field groups on AMD64, including the v0.49.3 and v0.56.2 source pins, custom port mappings, two API keys and refusal of unsupported engine lists. Check both storage targets before recreating a container.
- [GBrain storage replay](https://github.com/wgross19/aio-fleet/actions/runs/49682159966) covered twelve revisions in six groups on AMD64 and ARM64. [Interrupted schema upgrades](https://github.com/wgross19/aio-fleet/actions/runs/49693781280) exercised a populated schema 343 backup and targets 350 and 351. Retain the original writer identity. Reading a document cannot establish that writes work.
- [Honcho migration tests](https://github.com/wgross19/aio-fleet/actions/runs/49684896949) exercised six interruption points between 3.7.0 and 3.8.1 on both architectures with a test provider and separate recovery. The six historical template revisions have one field set. Keep the original signing key. This exercise cannot certify every public 3.3.0 starting image.

These are isolated tests. They do not establish that a specific image has been promoted, that an older ARM64 binary is usable or that Unraid Docker Manager applied a new template to an existing container. The original measurements below retain their original scope.

## December 15 public image baseline

On December 15, 2026, [Fleet checked the previous two public versions](https://github.com/wgross19/aio-fleet/actions/runs/49487100356) of each app on its advertised CPU architectures. Docker Hub and GHCR returned the same platform digest for all ten combinations. Five combinations passed the startup and restart exercise. The other five need investigation before they can serve as upgrade baselines.

| App         | Release and test log                                                                                 | CPU   | Result       | Ready after start / restart (s) | Peak memory (MiB) | Image (MiB) | Data (MiB) |
| ----------- | ---------------------------------------------------------------------------------------------------- | ----- | ------------ | ------------------------------- | ----------------- | ----------- | ---------- |
| fastcrw-aio | [v0.39.1-aio.1](https://github.com/wgross19/aio-fleet/actions/runs/49487100356/job/152344391657)     | amd64 | Ready twice  | 0.09 / 0.10                     | 12.0              | 282.4       | 0.02       |
| fastcrw-aio | [v0.37.2-aio.1](https://github.com/wgross19/aio-fleet/actions/runs/49487100356/job/152344391657)     | amd64 | Ready twice  | 0.09 / 0.09                     | 11.9              | 281.4       | 0.02       |
| gbrain-aio  | [v0.60.764.0-aio.1](https://github.com/wgross19/aio-fleet/actions/runs/49487100356/job/152344392205) | amd64 | Ready twice  | 9.29 / 6.18                     | 735.1             | 1239.4      | 102.48     |
| gbrain-aio  | [v0.60.607.0-aio.1](https://github.com/wgross19/aio-fleet/actions/runs/49487100356/job/152344392205) | amd64 | Ready twice  | 6.19 / 6.18                     | 671.8             | 1156.5      | 97.95      |
| gbrain-aio  | [v0.60.764.0-aio.1](https://github.com/wgross19/aio-fleet/actions/runs/49487100356/job/152344392066) | arm64 | Ready twice  | 9.26 / 6.19                     | 738.5             | 1266.6      | 102.48     |
| gbrain-aio  | [v0.60.607.0-aio.1](https://github.com/wgross19/aio-fleet/actions/runs/49487100356/job/152344392066) | arm64 | Timed out    | —                               | —                 | —           | —          |
| honcho-aio  | [v3.3.0-aio.2](https://github.com/wgross19/aio-fleet/actions/runs/49487100356/job/152344392263)      | amd64 | Timed out    | —                               | —                 | —           | —          |
| honcho-aio  | [v3.3.0-aio.1](https://github.com/wgross19/aio-fleet/actions/runs/49487100356/job/152344392263)      | amd64 | Timed out    | —                               | —                 | —           | —          |
| honcho-aio  | [v3.3.0-aio.2](https://github.com/wgross19/aio-fleet/actions/runs/49487100356/job/152344392145)      | arm64 | Timed out    | —                               | —                 | —           | —          |
| honcho-aio  | [v3.3.0-aio.1](https://github.com/wgross19/aio-fleet/actions/runs/49487100356/job/152344392145)      | arm64 | Exited early | —                               | —                 | —           | —          |

## What the test measured

Each test used a native GitHub-hosted Linux runner, an empty installation, a two-CPU quota and a 3 GiB memory limit with no extra swap. Containers had loopback networking only. No customer files or accounts were used. The runner checked the local health endpoint ten times, restarted the same container, then repeated the check. GBrain used local HTTPS with certificate verification disabled for its test certificate. Honcho used a dummy local provider with no reachable model. Its boot timeout was seven minutes. The other apps had four minutes.

Readiness starts after Docker returns from start or restart and excludes image pull time. Polling can add about three seconds. Peak memory is the larger of the two cgroup readings. Image size comes from Docker. Data is the observed usage of the test app's mounted directories. Host filesystem overhead, model files, backups and active workloads require additional space. These are small-workload observations. Sizing a real deployment requires representative operations and upgrade tests at the proposed limits.

## Upgrade cautions

- **FastCRW** passed the empty-install checks. Inspect existing host mappings before recreation. Old templates may have left files in anonymous volumes. Back up any data you need to keep before changing the storage layout.
- **GBrain** on arm64 failed to serve HTTPS on the older release. The log contained an executable-format error. The newer release passed the same probe. An empty-install result cannot verify migration of a populated brain.
- **Honcho** did not reach a healthy API in this offline fixture. The older arm64 image exited early with an executable-format error. These results do not diagnose a particular user's deployment. Keep working installations and backups intact while the failing cases are investigated.

A complete release record additionally needs functional tests, saved-template replay, populated upgrades, recovery evidence and distribution checks. The [machine-readable results](image-observations.json) include platform digests and timestamps for each run.

## Upgrade and recovery rehearsals

These exercises used disposable data on GitHub runners. Each result covers the named revision, platform and settings. It does not establish what is installed on a user's server. See the [current catalog report](https://github.com/wgross19/awesome-unraid/actions/workflows/reliability.yml) for listing verification.

### FastCRW

The [amd64 exercise](https://github.com/wgross19/aio-fleet/actions/runs/49492976074/job/152363940751) built [CRW v0.56.2](https://github.com/fastcrw/crw/commit/4e624aaf972db2d467256a01da4a3d31b17bbd38) with [this wrapper](https://github.com/wgross19/fastcrw-aio/commit/89dea8e1d57a100b2541d9cbc428be0bb958dc11). It reused one local image for an empty install and replacements of both versions in the table. It verified a controlled search response, text generated by JavaScript and files retained through recreation in both mounted directories. The fixture used CRW's test-only local address setting on an internal network. Keep private-network access protections enabled in production.

With two CPUs and a 3 GiB limit, the largest observed memory peak across six short workloads was 19.6 MiB. Each workload used a single local article and one search result. This does not establish RAM requirements for concurrent real sites or large documents. This particular run used mounted directories. It did not establish migration of anonymous Docker volumes.

### Honcho

The [native arm64 suite](https://github.com/wgross19/aio-fleet/actions/runs/49493769378/job/152366562996) passed 45 checks on [the merged wrapper](https://github.com/wgross19/honcho-aio/commit/d9cdc943979421567f317d0c284e985e2763e4d4). It seeded messages on the previous image, replaced it on the same storage, checked new writes and restarted. This used a named Docker network and dummy model settings. It does not establish successful model inference, the minimum usable RAM or support for the earlier packaging revision. The separate offline test in the table used no network interface beyond loopback.

[Follow-up on network conditions](https://github.com/wgross19/aio-fleet/actions/runs/49495682144) used the same two CPU and 3 GiB limits. The readiness deadline was 120 seconds with four-second polling.

| Version      | CPU   | Normal bridge           | Internal bridge | No external interface |
| ------------ | ----- | ----------------------- | --------------- | --------------------- |
| v3.3.0-aio.2 | amd64 | Ready in 16.4 s         | Timed out       | Timed out             |
| v3.3.0-aio.2 | arm64 | Ready in 12.2 s         | Timed out       | Timed out             |
| v3.3.0-aio.1 | amd64 | Ready in 16.4 s         | Timed out       | Timed out             |
| v3.3.0-aio.1 | arm64 | Executable-format error | Not repeated    | Not repeated          |

The timed-out runs showed DNS and download errors. For a first boot on a restricted network, check the logs and verify outbound access with your network administrator. The older ARM64 binary failed even on the normal bridge. Changing network settings cannot repair it.

### GBrain

An initial packaged recovery exercise uncovered two live Unix sockets during backup. With [the updated helper](https://github.com/wgross19/aio-fleet/pull/35), the [successful rerun](https://github.com/wgross19/aio-fleet/actions/runs/49493788903/job/152366626933) compared the restored document and password file, started an isolated copy of the PostgreSQL cluster and confirmed a new write survived restart while the original database stayed unchanged. The test used split storage. It did not query a live user's brain or verify all historical mounts.

The [amd64 app check](https://github.com/wgross19/aio-fleet/actions/runs/49494678629/job/152369808773) also passed all 14 integration cases. Its nested release suite ran 71 checks, including both ownership scenarios. This covers the [merged wrapper](https://github.com/wgross19/gbrain-aio/commit/37319e9f87f172fed1b14826dd6de0de178db9e8) at its tested pins.

The [legacy storage exercise](https://github.com/wgross19/aio-fleet/actions/runs/49497733544/job/152379993078) recreated a populated installation twice using two historical mappings. It retained only the appdata root at `/data/aio` and the documents at `/my-brain`. With the `AIO_APPDATA` field absent, PostgreSQL still used `/data/aio/data/postgres`. The original document, a new document and new SQL writes remained readable after recreation. This tests those storage mappings independently of MCP and external providers.

The [native arm64 run](https://github.com/wgross19/aio-fleet/actions/runs/49497136367/job/152377916044) passed the same 71 release checks on the merged revision. The [later storage recovery](#proposed-image-upgrades) covers a failed HTTPS start on the older ARM64 image. It does not make that binary usable for rollback.
