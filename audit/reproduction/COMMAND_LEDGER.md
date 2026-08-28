# Command ledger

| Purpose | Command or script | Expected interpretation |
|---|---|---|
| protected bytes | `verify_protected.ps1` | exact hash/bundle comparison |
| source/label/citation scan | `source_integrity.py <tree>` | zero scanner defects required for each R1 tree |
| P exact and mutations | `validation/plm_4b_p_interior_k6/tests/test_verify_exact_identities.py` | unit-test success supports finite certificate |
| O exact and mutations | `validation/plm_4b_o_interior_k7/tests/test_verify_exact_identities.py` | includes hidden-outcome-term corruption |
| ab exact and raw-law falsifier | two `validation/plm_4b_ab_native_k9/tests/` scripts | includes common-reference, public-leak, and constant-chain fixtures |
| M exact and raw-law falsifier | two `validation/plm_4b_common_stochastic_k10/tests/` scripts | includes class, coordinate, and raw-law corruptions |
| source-integrity mutation gate | `validation/plm_4b_proof_complete_r1/tests/test_source_integrity_gate.py` | protected historical tree must expose five registered defects; R1 trees must be clean |
| build | project-local `tectonic.exe <copied-main.tex> --outdir <new-output> --keep-logs` | exit zero plus log review |
| render | bundled `pdftoppm.exe -png -r 144 <pdf> <prefix>` | one PNG per page for human visual review |

The H0 execution transcript is stored under the timestamped run directory produced by `run_all.ps1`.

The first run, `runs/20260824-025903/`, stopped before tests/build because an initial helper mixed the R1 legacy bundle identifier with a newly implemented serializer. The transcript is retained. The corrected helper separately preserves the legacy anchor record and uses an explicit H0-normalized serializer, named hashes, file counts, and a post-freeze write barrier; the complete rerun is `runs/20260824-030422/`. This tooling event is not interpreted as protected drift or as mathematical evidence.
