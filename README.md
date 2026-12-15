# Unraid App Factory Catalog

Community Applications catalog for Unraid AIO application templates produced by the Unraid App Factory.

## Reliability

[December 2026 startup, upgrade and recovery tests](docs/image-observations.md) cover ten combinations of public image versions and CPU architectures. Review the storage cautions, network requirements and tested upgrade paths before updating.

[Open the public reliability runs](https://github.com/wgross19/awesome-unraid/actions/workflows/reliability.yml?query=branch%3Amain) and select the latest completed run to see the report in its summary. A successful reporting job means the dashboard ran. Read the individual application results below the job list.

| Application | Setup and support | Release history |
|---|---|---|
| fastcrw-aio | [Installation](https://github.com/wgross19/fastcrw-aio#readme) | [Versions and notes](https://github.com/wgross19/fastcrw-aio/releases) |
| gbrain-aio | [Installation](https://github.com/wgross19/gbrain-aio#readme) | [Versions and notes](https://github.com/wgross19/gbrain-aio/releases) |
| honcho-aio | [Installation](https://github.com/wgross19/honcho-aio#readme) | [Versions and notes](https://github.com/wgross19/honcho-aio/releases) |

Stable records describe the last release with complete evidence. Held attempts remain separate. Unverified means the Factory has no qualifying public record for that entry. It makes no claim about the installed version. The dashboard checks both records daily and after catalog changes.

The same report checks the [served CA feed](https://assets.ca.unraid.net/feed/applicationFeed.json). A match requires a single listing with the expected template URL, repository, help text and field definitions. The feed removes angle brackets from some placeholders. When it omits change notes, the report compares the entire linked XML file with the catalog and states where the notes were verified. A pending or unavailable result leaves distribution unconfirmed. When the primary feed is inaccessible, the report identifies the [CA plugin's backup feed](https://raw.githubusercontent.com/Squidly271/AppFeed/master/applicationFeed.json) separately. A match there leaves the primary listing unconfirmed. Feed propagation is independent of image publication.

Before updating a stateful app, save the template, protect your credentials and verify a restorable copy of all data. Check the app's release notes before rolling back. Older images may require a matching database backup.

## Ownership

- Source AIO repositories own Dockerfiles, runtime behavior, tests, releases, and app documentation.
- `aio-fleet` owns validation and catalog synchronization policy.
- This repository owns the published Community Applications XML, icons, screenshots, and maintainer profile.

## Catalog workflow

1. Validate the source app repository through `aio-fleet`.
2. Publish and verify the application image.
3. Synchronize the source XML and assets into this repository.
4. Review the catalog pull request.
5. Install the template through Unraid Community Applications.

- Available templates: 3

### Available Templates (3)

- **[fastcrw-aio](fastcrw-aio.xml)**
- **[gbrain-aio](gbrain-aio.xml)**
- **[honcho-aio](honcho-aio.xml)**

## Published Image Packages

- Published image packages: 3

| Image | Purpose |
|---|---|
| [`dub19/fastcrw-aio`](https://hub.docker.com/r/dub19/fastcrw-aio) | FastCRW search and scrape backend |
| [`dub19/gbrain-aio`](https://hub.docker.com/r/dub19/gbrain-aio) | GBrain knowledge service |
| [`dub19/honcho-aio`](https://hub.docker.com/r/dub19/honcho-aio) | Honcho memory service |

## Star History

[![Star History Chart](https://api.star-history.com/svg?repos=wgross19/awesome-unraid,wgross19/fastcrw-aio,wgross19/gbrain-aio,wgross19/honcho-aio&type=Date)](https://star-history.com/#wgross19/awesome-unraid&wgross19/fastcrw-aio&wgross19/gbrain-aio&wgross19/honcho-aio&Date)
