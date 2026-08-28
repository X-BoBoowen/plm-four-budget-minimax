# Fresh-extraction report

Verification time: `2026-08-24T13:19:02.8377862+08:00`.

The ZIP was extracted into a newly created temporary directory that was not part of the staging tree or archive and was removed after verification.

| Gate | Result |
|---|---|
| ZIP file entries | `10` |
| Expected whitelist entries | `10` |
| Directory entries | `0` |
| External manifest rows | `10` |
| Internal manifest rows | `9` |
| Derivation-ledger rows | `10` |
| Extracted entry set equals whitelist | PASS |
| Every extracted hash/size equals external manifest | PASS |
| Every non-self hash/size equals internal manifest | PASS |
| Source and derivative provenance resolves | PASS |
| Candidate equals controlling PDF | PASS |
| Candidate hash record agrees | PASS |
| PDF anonymity | PASS |
| Review form has all 24 fields/scales | PASS |
| All reviewer fields and checkboxes blank | PASS |
| README works from archive root | PASS |
| Neutrality and information isolation | PASS |
| Reusable unchanged for multiple independent reviewers | PASS |
| Unexplained sensitive hits | `0` |

`PACKAGE_MANIFEST.tsv` excludes only itself to avoid a self-hash cycle. The external manifest covers all ten entries, including the internal manifest.
