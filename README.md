# Unraid App Factory Catalog

Community Applications catalog for Unraid AIO application templates produced by the Unraid App Factory.

## Installing or updating

Use the published templates below for new installations. **An existing container can keep its saved settings after an image update.** Check its image, mounts, credentials and host ports before applying a change. A source XML can include features that are still being tested. The XML format number `version="2"` alone does not identify which fields you have.

| Application | New install                                                    | Existing install                                                                           | Release history                                                        |
| ----------- | -------------------------------------------------------------- | ------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------- |
| FastCRW     | [Installation](https://github.com/wgross19/fastcrw-aio#readme) | [Update and rollback](https://github.com/wgross19/fastcrw-aio/blob/main/docs/upgrading.md) | [Versions and notes](https://github.com/wgross19/fastcrw-aio/releases) |
| GBrain      | [Installation](https://github.com/wgross19/gbrain-aio#readme)  | [Update and rollback](https://github.com/wgross19/gbrain-aio/blob/main/docs/upgrading.md)  | [Versions and notes](https://github.com/wgross19/gbrain-aio/releases)  |
| Honcho      | [Installation](https://github.com/wgross19/honcho-aio#readme)  | [Update and rollback](https://github.com/wgross19/honcho-aio/blob/main/docs/upgrading.md)  | [Versions and notes](https://github.com/wgross19/honcho-aio/releases)  |

If you use FastCRW, check for anonymous Docker volumes before replacing the container. For GBrain or Honcho, keep a restorable backup of all storage and the original credentials together. Avoid pointing a previous image at a database that has already been migrated.

## Reliability

The [proposed image tests](docs/image-observations.md#proposed-image-upgrades) covered nine starting images across 15 image and CPU combinations. Twelve began with working applications. Three older ARM64 images needed recovery tests. Check the platform, digest and storage layout before choosing an update or rollback image. The [earlier upgrade trial](docs/image-observations.md#native-upgrade-trial) and [public startup measurements](docs/image-observations.md#december-15-public-image-baseline) describe separate test runs.

[Open the public reliability runs](https://github.com/wgross19/awesome-unraid/actions/workflows/reliability.yml?query=branch%3Amain) and select the latest completed run to see the report in its summary. A successful reporting job means the dashboard ran. Read the individual application results below the job list.

Stable records describe the last release with complete evidence. Held attempts remain separate. Unverified means the Factory has no qualifying public record for that entry. It makes no claim about the installed version. The dashboard checks both records daily and after catalog changes.

The same report checks the [served CA feed](https://assets.ca.unraid.net/feed/applicationFeed.json). A match requires a single listing with the expected template URL, repository, help text and field definitions. The feed removes angle brackets from some placeholders. When it omits change notes, the report compares the entire linked XML file with the catalog and states where the notes were verified. A pending or unavailable result leaves distribution unconfirmed. When the primary feed is inaccessible, the report identifies the [CA plugin's backup feed](https://raw.githubusercontent.com/Squidly271/AppFeed/master/applicationFeed.json) separately. A match there leaves the primary listing unconfirmed. Feed propagation is independent of image publication.

## Ownership

- Source AIO repositories own Dockerfiles, runtime behavior, tests, releases, and app documentation.
- `aio-fleet` owns validation and catalog synchronization policy.
- This repository owns the published Community Applications XML, icons, screenshots, and maintainer profile.

## Catalog workflow

1. Validate the source app repository through `aio-fleet`.
2. Publish and verify the application image.
3. Synchronize the source XML and assets into this repository.
4. Review the catalog pull request.
5. Verify the merged XML and linked assets in the primary Community Applications feed. Test a clean install and an update with saved settings separately.

- Available templates: 3

### Available Templates (3)

- **[fastcrw-aio](fastcrw-aio.xml)**
- **[gbrain-aio](gbrain-aio.xml)**
- **[honcho-aio](honcho-aio.xml)**

## Published Image Packages

- Published image packages: 3

| Image                                                             | Purpose                           |
| ----------------------------------------------------------------- | --------------------------------- |
| [`dub19/fastcrw-aio`](https://hub.docker.com/r/dub19/fastcrw-aio) | FastCRW search and scrape backend |
| [`dub19/gbrain-aio`](https://hub.docker.com/r/dub19/gbrain-aio)   | GBrain knowledge service          |
| [`dub19/honcho-aio`](https://hub.docker.com/r/dub19/honcho-aio)   | Honcho memory service             |

## Star History

[![Star History Chart](https://api.star-history.com/svg?repos=wgross19/awesome-unraid,wgross19/fastcrw-aio,wgross19/gbrain-aio,wgross19/honcho-aio&type=Date)](https://star-history.com/#wgross19/awesome-unraid&wgross19/fastcrw-aio&wgross19/gbrain-aio&wgross19/honcho-aio&Date)
