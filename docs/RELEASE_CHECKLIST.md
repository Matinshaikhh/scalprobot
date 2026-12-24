# Release checklist

Proposed next release: a maintenance release; choose the version only after reviewing existing version identifiers and tags. See [historical release notes](RELEASE_NOTES.md) and [changelog](../CHANGELOG.md).

## Proposed release notes

- Add MIT licensing for original project software and document third-party exclusions.
- Add contributor guidance, responsible security reporting, and issue/PR templates.
- Correct ignore rules for source files and build utilities.
- Add offline repository checks for Python syntax, required files and selected credential patterns.
- No intended changes to MQL5 trading logic.

## Release gates

- [ ] Confirm copyright ownership, third-party code notices and market-data redistribution rights; remove restricted data if necessary.
- [ ] Review a complete secret scan including Git history; rotate any exposed credentials.
- [ ] Confirm repository hygiene workflow passes.
- [ ] Compile the relevant MQL5 targets in an isolated MetaEditor installation; record actual results.
- [ ] Run relevant demo/Strategy Tester integration harnesses; record actual results and platform build.
- [ ] Review changes and merge the maintenance PR.
- [ ] Select a version consistent with existing tags and source version identifiers.
- [ ] Create the GitHub release against the exact verified commit.

Do not describe historical results as newly executed tests or claim profitability. Do not attach proprietary market data, credentials or unverified binaries to the release.
