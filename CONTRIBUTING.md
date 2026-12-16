# Contributing

This repo is intentionally small and distribution-focused.

## What Belongs Here

- published Unraid `*.xml` templates
- the repository-level `ca_profile.xml`
- shared icon assets referenced by those templates
- lightweight documentation about repo structure and maintenance

## What Usually Does Not Belong Here

- app runtime code
- upstream integration logic
- large app-specific setup guides that are better maintained in the source AIO repo

## Workflow

1. Make changes in the source AIO repo when the change is app-specific.
2. Review the image digests, platforms and release evidence. Wait for the matching public image before opening the XML and asset sync PR. Compare the release revision with the source README and upgrade guide.
3. Keep `TemplateURL`, `Icon` and maintainer profile assets pointed at the intended raw `awesome-unraid/main/...` files. Verify project, support and readme destinations. Preserve saved fields, masking, path modes, port mappings and defaults.
4. Run `validate-catalog` and `catalog-audit` in [Fleet](https://github.com/wgross19/aio-fleet) with `--catalog-path ../awesome-unraid` for sibling checkouts. Require the catalog check on the reviewed head.
5. Confirm the [served listing](https://assets.ca.unraid.net/feed/applicationFeed.json) after merge. Review the [report](https://github.com/wgross19/awesome-unraid/actions/workflows/reliability.yml), including any unresolved fields or missing release evidence. Verify a new install and a saved-template upgrade separately. Keep [user guidance](README.md#installing-or-updating) accurate if either needs manual intervention.
