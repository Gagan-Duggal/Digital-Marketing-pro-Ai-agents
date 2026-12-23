# v0.3.0 release validation

The GitHub v0.3.0 pre-release is published. This is not a claim of live production readiness or PyPI publication.

## Recorded automated evidence

- [x] Python tests and package build passed on main commit 926a53a: https://github.com/Gagan-Duggal/Digital-Marketing-pro-Ai-agents/actions/runs/47106393815
- [x] Deployment smoke tests passed on that commit: https://github.com/Gagan-Duggal/Digital-Marketing-pro-Ai-agents/actions/runs/47106394198
- [x] GitHub pre-release is published.

## Before stable promotion

- [ ] Confirm tag resolves to the reviewed commit and verify clean wheel installation.
- [ ] Check current PyPI version and trusted publisher configuration after ownership transfer.
- [ ] Verify cloud provider calls with authorized credentials and bounded spending.
- [ ] Verify opt-in SerpAPI, Google Ads and Meta requests with authorized credentials and document coverage.
- [ ] Manually validate dashboard interactions and report downloads.
- [ ] Review dependency/security findings, license metadata and known limitations.
- [ ] Obtain maintainer approval before stable promotion.

The existing Publish package to PyPI workflow is manually dispatched with the release tag. Verify the PyPI trusted publisher owner, repository, workflow filename and environment before dispatching. PyPI uploads are permanent versioned distributions; a GitHub pre-release flag does not change Python package version semantics.
