# AGENTS.md

This repository is the central Unraid catalog for the broader AIO portfolio.

## Repository intent

- Treat this repo as the source of truth for CA-facing XML and icon assets.
- Keep catalog content accurate, stable, and user-facing.
- Favor consistency and clarity over one-off exceptions.

## Engineering expectations

- External repo sync flows should create or update PRs rather than pushing directly to protected branches.
- Keep template, icon, and catalog metadata aligned with the app repos they represent.
- Avoid stale or placeholder catalog content.

## Release model

- This repo is a continuously updated catalog on `main`, not a formal release-managed artifact repo.
- `CHANGELOG.md` may still be refreshed automatically to summarize catalog history.
- Keep changelog-friendly Conventional Commit titles and PR titles so catalog history stays readable.

## Catalog expectations

- User-facing metadata must remain accurate:
  - `Project`
  - `Support`
  - `TemplateURL`
  - `Icon`
  - `Overview`
  - `Category`
- Support links should point to the intended public support destination.
- Icons and XML assets should remain in sync with the catalog README and docs.

## Before merging a catalog change

- Verify the source revision, exact public image on each supported architecture and corresponding [release route](https://github.com/wgross19/aio-fleet/blob/main/production.json). Do not copy fields ahead of a compatible image.
- Compare every effective v2 `Config` target, required flag, default, mode, protocol and secret mask. A legacy volume declaration cannot prove a v2 path exists. Check the source README, upgrade and rollback instructions, and links from the [catalog](README.md).
- Require `validate-catalog` on the actual PR head. After merge, check the [primary listing](https://assets.ca.unraid.net/feed/applicationFeed.json), linked XML and assets separately. A successful reporting job or backup-feed match cannot establish delivery.
- Keep [historical measurements](docs/image-observations.md) scoped to the tested images, platforms and fixtures. Record later evidence separately. Never publish actual saved templates, secrets, private hosts or user data.

## Community Apps expectations

- Maintain CA-readiness as a first-class concern.
- Keep repository content suitable for public review and moderation.
- Do not assume private operational context or unpublished internal tooling.

## Delivery after merge

Preserve both first-attempt validator runs. A lagging primary timestamp leaves the release open. Fleet must recheck served XML and icon bytes, configuration and public delivery at closure. The legacy reliability report expects public-release.yml and separate evidence files. Treat missing receipts as unverified. Do not synthesize them.

## Code Review Rules

Report concrete regressions introduced by the diff. Point to the changed line, describe the affected scenario and explain the impact. Distinguish repository evidence from live Unraid testing.

- Flag catalog changes that direct installs to the wrong image or require features absent from a published architecture. Match the app’s released XML and public image before advertising new fields.
- Compare effective v2 `Config` entries with the prior saved interface. Flag lost persistence, changed mount modes, ignored custom ports or exposed secret defaults. A legacy volume declaration alone cannot provide a v2 mapping.
- Check that template, icon and support links resolve to the intended public app. Flag claims of Community Applications delivery based solely on a merge, backup feed or reporting job. Verify the primary listing and served assets separately.
