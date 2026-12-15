# Public image observations

On December 15, 2026, [Fleet checked the previous two public versions](https://github.com/wgross19/aio-fleet/actions/runs/49487100356) of each app on its advertised CPU architectures. Docker Hub and GHCR returned the same platform digest for all ten combinations. Five combinations passed the startup and restart exercise. The other five need investigation before they can serve as upgrade baselines.

| App | Release and test log | CPU | Result | Ready after start / restart (s) | Peak memory (MiB) | Image (MiB) | Data (MiB) |
|---|---|---|---|---|---|---|---|
| fastcrw-aio | [v0.39.1-aio.1](https://github.com/wgross19/aio-fleet/actions/runs/49487100356/job/152344391657) | amd64 | Ready twice | 0.09 / 0.10 | 12.0 | 282.4 | 0.02 |
| fastcrw-aio | [v0.37.2-aio.1](https://github.com/wgross19/aio-fleet/actions/runs/49487100356/job/152344391657) | amd64 | Ready twice | 0.09 / 0.09 | 11.9 | 281.4 | 0.02 |
| gbrain-aio | [v0.60.764.0-aio.1](https://github.com/wgross19/aio-fleet/actions/runs/49487100356/job/152344392205) | amd64 | Ready twice | 9.29 / 6.18 | 735.1 | 1239.4 | 102.48 |
| gbrain-aio | [v0.60.607.0-aio.1](https://github.com/wgross19/aio-fleet/actions/runs/49487100356/job/152344392205) | amd64 | Ready twice | 6.19 / 6.18 | 671.8 | 1156.5 | 97.95 |
| gbrain-aio | [v0.60.764.0-aio.1](https://github.com/wgross19/aio-fleet/actions/runs/49487100356/job/152344392066) | arm64 | Ready twice | 9.26 / 6.19 | 738.5 | 1266.6 | 102.48 |
| gbrain-aio | [v0.60.607.0-aio.1](https://github.com/wgross19/aio-fleet/actions/runs/49487100356/job/152344392066) | arm64 | Timed out | — | — | — | — |
| honcho-aio | [v3.3.0-aio.2](https://github.com/wgross19/aio-fleet/actions/runs/49487100356/job/152344392263) | amd64 | Timed out | — | — | — | — |
| honcho-aio | [v3.3.0-aio.1](https://github.com/wgross19/aio-fleet/actions/runs/49487100356/job/152344392263) | amd64 | Timed out | — | — | — | — |
| honcho-aio | [v3.3.0-aio.2](https://github.com/wgross19/aio-fleet/actions/runs/49487100356/job/152344392145) | arm64 | Timed out | — | — | — | — |
| honcho-aio | [v3.3.0-aio.1](https://github.com/wgross19/aio-fleet/actions/runs/49487100356/job/152344392145) | arm64 | Exited early | — | — | — | — |

## What the test measured

Each test used a native GitHub-hosted Linux runner, an empty installation, a two-CPU quota and a 3 GiB memory limit with no extra swap. Containers had loopback networking only. No customer files or accounts were used. The runner checked the local health endpoint ten times, restarted the same container, then repeated the check. GBrain used local HTTPS with certificate verification disabled for its test certificate. Honcho used a dummy local provider with no reachable model. Its boot timeout was seven minutes. The other apps had four minutes.

Readiness starts after Docker returns from start or restart and excludes image pull time. Polling can add about three seconds. Peak memory is the larger of the two cgroup readings. Image size comes from Docker. Data is the observed usage of the test app's mounted directories. Host filesystem overhead, model files, backups and active workloads require additional space. These are small-workload observations. Sizing a real deployment requires representative operations and upgrade tests at the proposed limits.

## Upgrade cautions

- **FastCRW** passed the empty-install checks. Inspect existing host mappings before recreation. Old templates may have left files in anonymous volumes. Back up any data you need to keep before changing the storage layout.
- **GBrain** on arm64 failed to serve HTTPS on the older release. The log contained an executable-format error. The newer release passed the same probe. An empty-install result cannot verify migration of a populated brain.
- **Honcho** did not reach a healthy API in this offline fixture. The older arm64 image exited early with an executable-format error. These results do not diagnose a particular user's deployment. Keep working installations and backups intact while the failing cases are investigated.

A complete release record additionally needs functional tests, saved-template replay, populated upgrades, recovery evidence and distribution checks. The [machine-readable results](image-observations.json) include platform digests and timestamps for each run.
