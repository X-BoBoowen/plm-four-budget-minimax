# Reproducibility

## What the public mirror supports

The public archive supports four bounded forms of reproduction:

1. verifying public payload and controlling-artifact hashes;
2. recounting manifest classifications and binary types;
3. regenerating the analytic theory figure; and
4. running public archive-policy/exporter tests and selected public component validators.

It does not support a clean rebuild or complete validation replay of current Master-R13/Candidate-C11. The missing dependencies are explicit below.

## Verify hashes and counts

From the repository root in PowerShell:

```powershell
(Get-FileHash -Algorithm SHA256 -LiteralPath 'paper/master_r13/main.pdf').Hash
(Get-FileHash -Algorithm SHA256 -LiteralPath 'paper/iclr2027_candidate_c11/main.pdf').Hash

$public = Import-Csv 'manifests/PUBLIC_FILE_MANIFEST.tsv' -Delimiter "`t"
$excluded = Import-Csv 'manifests/EXCLUSION_LEDGER.tsv' -Delimiter "`t"
$thirdParty = Import-Csv 'manifests/THIRD_PARTY_LEDGER.tsv' -Delimiter "`t"
$metadata = Get-Content -Raw 'manifests/SNAPSHOT_METADATA.json' | ConvertFrom-Json
$public.Count -eq $metadata.accounting.public_manifest_count
$excluded.Count -eq $metadata.accounting.exclusion_count
$thirdParty.Count -eq $metadata.accounting.third_party_count
($public.Count + $excluded.Count) -eq $metadata.accounting.public_plus_exclusion_total
```

Expected controlling hashes:

```text
Master-R13  A69E3096BAA1C0268E95B0992A8E4583E35E272A89666972E91195D643D591F8
Candidate-C11  A69E3096BAA1C0268E95B0992A8E4583E35E272A89666972E91195D643D591F8
```

Use [SNAPSHOT_METADATA.json](../manifests/SNAPSHOT_METADATA.json) as the binding source for the freeze time, counts, exclusion histogram, inventory digest, ledger hashes, and controlling-artifact bindings. Verify individual tracked files against [SHA256SUMS.txt](../manifests/SHA256SUMS.txt); use [CONTROLLING_ARTIFACTS.tsv](../manifests/CONTROLLING_ARTIFACTS.tsv) for the row-level artifact roles.

## Regenerate the analytic figure

Requirements: Python, NumPy, and Matplotlib. From `paper/master_r13/` run:

```text
<PYTHON_EXECUTABLE> figures/+generate_theory_summary.py
```

The script and contract are public:

- [generator](../paper/master_r13/figures/+generate_theory_summary.py);
- [figure README](../paper/master_r13/figures/README.md); and
- [figure contract](../paper/master_r13/figures/+FIGURE_CONTRACT.md).

The figure is generated from analytic formulas. It contains no empirical measurements or simulated performance evidence. The audited environment expected the CSV and PNG to reproduce byte-for-byte; PDF timestamps and generated SVG identifiers may vary without changing the plotted content.

## Run public archive tests

The archive release mechanics have three PowerShell test suites:

```powershell
pwsh -File tests/public_archive_policy.tests.ps1
pwsh -File tests/build_public_snapshot.tests.ps1
pwsh -File tests/build_public_snapshot.adversarial.tests.ps1
```

The exporter tests use temporary fixture directories and may need a working Python interpreter for sanitized executable checks. They test inclusion, exclusion, sanitization, hashing, duplicate handling, destination preflight, and source immutability. They do not test the PLM theorem.

Selected mathematical component validators are public under [`validation/`](../validation/). Follow each subtree's test ledger rather than assuming one repository-wide command covers the current theorem.

## Older frozen reproduction workflow

[`audit/reproduction/`](../audit/reproduction/) preserves a Windows/PowerShell 7 workflow using Python, Tectonic 0.17.0, Poppler, cached TeX resources, and a font configuration. Its [environment record](../audit/reproduction/ENVIRONMENT.md) and [run script](../audit/reproduction/run_all.ps1) are sanitized derivatives.

That script targets Candidate-C1-R1 and Master-R3. It is historical evidence, not a one-command R13/C11 replay. Its `<WINDOWS_USER_PROFILE>` placeholders must be replaced with equivalent local executable paths, and the original workflow also expects project-local dependencies that may not be present in this mirror.

## What cannot be reproduced from this mirror alone

The current public source tree omits:

- Master-R13 and Candidate-C11 Appendix A source;
- Master-R13 and Candidate-C11 Appendix B source;
- current `test_revision.py` and `verify_build.py` sources;
- ICLR conference style and bibliography style files;
- third-party full texts and extracted source payloads;
- build logs, page renders, contact sheets, caches, and closed package archives.

These omissions are recorded in [EXCLUSION_LEDGER.tsv](../manifests/EXCLUSION_LEDGER.tsv) and [THIRD_PARTY_LEDGER.tsv](../manifests/THIRD_PARTY_LEDGER.tsv). Because `main.tex` inputs excluded Appendix A/B and excluded third-party templates, a clean controlling-manuscript build is not possible from the public mirror alone. The R10/C8 build/test/proof-replay results are preserved as historical audit records under [`audit/plm_4b_c7_final_bounded_revision_r0/`](../audit/plm_4b_c7_final_bounded_revision_r0/), not claimed as a fresh public R13/C11 rebuild.

The controlling PDFs record all substantive main text through page 9 and non-counted material beginning on page 10. Author review and responsibility are recorded separately from the hash/layout checks; those checks do not create independent external-human review or audit. The archive itself is not submission, acceptance, novelty, priority, OpenReview, or arXiv evidence.

## Interpretation limits

- Hash equality verifies bytes, not mathematical truth.
- A regression pass verifies registered checks, not every possible defect.
- A rendered-page match verifies recorded visual equivalence, not theorem correctness.
- An AI red-team pass is not independent external-human verification.
- Obtaining excluded third-party dependencies does not grant permission to redistribute them.

For evidence-type distinctions, see [VALIDATION_AND_AUDIT_INDEX.md](VALIDATION_AND_AUDIT_INDEX.md).
