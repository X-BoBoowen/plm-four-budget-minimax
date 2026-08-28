# Fresh-extraction verification

Verification completion time: `2026-08-24T04:01:23.1872425+08:00`.

M and S were extracted independently into distinct newly created temporary directories. Each directory was removed after its own verification and was never included in either archive.

| Check | Auditor M | Auditor S |
|---|---:|---:|
| ZIP SHA-256 | `5B4084A72DF944AC6CDD986794BCDBC9C7DC767B8401F5B33A273FD8E80F61D1` | `328D432FFC001E41EB38E9E769406D0DCC7ED856D95BB3A61FB6826EB783E900` |
| extracted entries | 36 | 28 |
| external manifest rows | 36 | 28 |
| internal manifest rows | 35 | 27 |
| provenance rows | 33 | 25 |
| all entry names relative and traversal-free | PASS | PASS |
| extracted entry set equals staging and ZIP set | PASS | PASS |
| every extracted hash and byte size matches external manifest | PASS | PASS |
| every non-self internal-manifest hash matches | PASS | PASS |
| every source and derivative hash in provenance resolves | PASS | PASS |
| byte-identical-copy rows are byte-identical | PASS | PASS |
| portable README equals frozen role template | PASS | PASS |
| `ENVIRONMENT_PORTABLE.md` reversible to its source under D00/D03 | PASS | N/A |
| anonymous PDF metadata | PASS | PASS |
| reference-stage isolation | PASS | PASS |
| role separation and forms | PASS | PASS |
| README usable from archive root | PASS | PASS |
| hard-coded machine path | 0 | 0 |
| unexplained sensitive hit | 0 | 0 |

`MANIFEST.tsv` intentionally excludes only itself to avoid a self-hash cycle; the external manifest includes every archive entry, including the internal manifest.

Fresh-extraction result: both roles `PASS` independently.
