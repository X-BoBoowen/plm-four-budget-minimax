# Public snapshot verification report

## Scope

This release includes two independent PowerShell entry points:

- `tools/scan_sensitive_content.ps1` scans an explicit safe path set, a UTF-8 path-set file, or the Git-tracked path set for sensitive normalized file names and UTF-8/PDF content.
- `tools/verify_public_snapshot.ps1 -RepositoryRoot <path>` is the default publication gate. It verifies the current Git index, separately scans tracked working-tree bytes, and checks every commit reachable from `HEAD`.

For the current tree, the verifier enforces path safety and modes, archive/build/cache exclusions, the 100,000,000-byte ceiling, binary magic and exact binary-path admission, payload/ledger/metadata consistency, authoritative freeze-record locator/hash/byte binding (including sensitive exclusion), the all-tracked-file checksum envelope, controlling artifacts, relative release-document links, current status language, Candidate-C11 anonymity, required notices, per-file AI-review labels, the two exact historical text-control exceptions, and sensitive-content scans of both index and worktree views.

For reachable history, it checks each author and committer identity, every tree path/mode, every newly encountered path/blob pair, archive magic, file size, sensitive text and PDF metadata/text, the policy-selected anonymous Candidate role, review labels, and commit-local policy/schema/manifest/control invariants whenever a historical tree carries a release snapshot. Envelope state follows parent lineages in topological chronological order: ancestors before the first complete six-file envelope receive the historical content scans without release-envelope requirements; the commit that first completes a lineage's envelope is always a release commit and receives the full checksum check, regardless of which sixth file it adds; after that transition, every descendant must retain all six files, with zero-file removal and partial retention reported separately. Other historical release commits are root releases or commits that create or change `SNAPSHOT_METADATA.json` or `SHA256SUMS.txt`; those commits receive the complete all-tracked checksum-envelope check. An intervening non-release commit may change only the two exporter/verifier scripts and their three regression suites; every other payload, document, manifest, or policy path fails closed, while the allowlisted tooling commits still receive the content scanner and commit-local release-invariant checks. The `-InternalCurrentTreeOnly` switch omits the history walk and is reserved for controlled tree construction or diagnostics; it is not a publication certificate.

## Commands

Run these commands from the repository root in PowerShell 7:

```powershell
pwsh -NoProfile -ExecutionPolicy Bypass -File tests/verify_public_snapshot.tests.ps1
pwsh -NoProfile -ExecutionPolicy Bypass -File tests/public_archive_policy.tests.ps1
pwsh -NoProfile -ExecutionPolicy Bypass -File tests/build_public_snapshot.tests.ps1
pwsh -NoProfile -ExecutionPolicy Bypass -File tests/build_public_snapshot.adversarial.tests.ps1
pwsh -NoProfile -ExecutionPolicy Bypass -File tools/scan_sensitive_content.ps1 -RepositoryRoot .
pwsh -NoProfile -ExecutionPolicy Bypass -File tools/verify_public_snapshot.ps1 -RepositoryRoot .
```

The supported Windows PowerShell 5.1 checks use only a process-local execution-policy bypass:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\tests\verify_public_snapshot.tests.ps1
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\tests\public_archive_policy.tests.ps1
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\tests\build_public_snapshot.tests.ps1
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\tests\build_public_snapshot.adversarial.tests.ps1
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\tools\scan_sensitive_content.ps1 -RepositoryRoot (Resolve-Path .)
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\tools\verify_public_snapshot.ps1 -RepositoryRoot (Resolve-Path .)
```

A clean-history clone-equivalent check uses an actual no-local clone of the intended successor publication ref, `main`, in a unique path containing spaces, then runs the scanner, default verifier, and four suites in both shells. The command documents the post-publication check; it does not claim that this local release task has pushed or updated `main`. No Git configuration change is required:

```powershell
$freshRoot = Join-Path ([System.IO.Path]::GetTempPath()) ('public snapshot fresh ' + [guid]::NewGuid().ToString('N'))
git clone --quiet --no-local --single-branch --branch main . $freshRoot
pwsh -NoProfile -ExecutionPolicy Bypass -File (Join-Path $freshRoot 'tools/scan_sensitive_content.ps1') -RepositoryRoot $freshRoot
pwsh -NoProfile -ExecutionPolicy Bypass -File (Join-Path $freshRoot 'tools/verify_public_snapshot.ps1') -RepositoryRoot $freshRoot
pwsh -NoProfile -ExecutionPolicy Bypass -File (Join-Path $freshRoot 'tests/verify_public_snapshot.tests.ps1')
pwsh -NoProfile -ExecutionPolicy Bypass -File (Join-Path $freshRoot 'tests/public_archive_policy.tests.ps1')
pwsh -NoProfile -ExecutionPolicy Bypass -File (Join-Path $freshRoot 'tests/build_public_snapshot.tests.ps1')
pwsh -NoProfile -ExecutionPolicy Bypass -File (Join-Path $freshRoot 'tests/build_public_snapshot.adversarial.tests.ps1')
powershell.exe -NoProfile -ExecutionPolicy Bypass -File (Join-Path $freshRoot 'tools/scan_sensitive_content.ps1') -RepositoryRoot $freshRoot
powershell.exe -NoProfile -ExecutionPolicy Bypass -File (Join-Path $freshRoot 'tools/verify_public_snapshot.ps1') -RepositoryRoot $freshRoot
powershell.exe -NoProfile -ExecutionPolicy Bypass -File (Join-Path $freshRoot 'tests/verify_public_snapshot.tests.ps1')
powershell.exe -NoProfile -ExecutionPolicy Bypass -File (Join-Path $freshRoot 'tests/public_archive_policy.tests.ps1')
powershell.exe -NoProfile -ExecutionPolicy Bypass -File (Join-Path $freshRoot 'tests/build_public_snapshot.tests.ps1')
powershell.exe -NoProfile -ExecutionPolicy Bypass -File (Join-Path $freshRoot 'tests/build_public_snapshot.adversarial.tests.ps1')
```

The temporary directory is removed only after resolving it beneath the intended temporary parent and confirming every command succeeded.

## Mutation coverage

The verifier suite runs 125 behavior tests. Its runtime mutations cover sensitive paths, emails, credentials and PDF metadata/text; archive suffixes and disguised archive magic; build intermediates, unsupported and unapproved binaries, the exact size boundary, path/mode hazards, index/worktree divergence, and redacted diagnostics. Release mutations cover public-manifest and checksum path/hash/byte equality, ledger schema and row fields, all required exclusion classes, removed and header-only ledgers, source totals, the exclusion histogram, inventory digest, freeze time and locator, forged authoritative-record hashes, coherent locator tampering, unrelated opaque placeholders, missing/mismatched/non-sensitive authority rows, every locked manifest hash, controlling-artifact bindings, required documents/links/status qualifications, Candidate anonymity, per-file AI-review notices and transformation provenance, broad legacy binary admission, and unexpected or moved text-control bytes. History mutations separately prove that non-release payload, document, manifest, and policy drift cannot use the narrow tooling allowlist to bypass the release envelope, that complete envelope removal is rejected both alone and when combined with payload/document/policy drift, and that a first-complete transition rejects a stale checksum while accepting a valid inherited checksum.

Two-commit history fixtures prove that a clean successor cannot hide unsafe ancestor content, an invalid ancestor author/committer identity, or a partial historical release envelope whose retained manifest is byte-identical to the current one. An additional repository-bound regression exercises the actual schema-v1 predecessor bytes with their commit-local policy while the successor uses schema v2. Exporter suites separately cover deterministic AI-review banners, combined sanitization without duplicate notices, source/public byte and hash provenance, snapshot metadata generation, source freeze/count/byte locks, destination authentication, exact authority-locator preservation, path/collision rules, executable-derivative validity, source immutability, and rerun determinism.

## Binding snapshot and release envelope

[SNAPSHOT_METADATA.json](../manifests/SNAPSHOT_METADATA.json) is the binding machine-readable record for the authoritative freeze, the original authority-record hash and byte count, source totals, public/exclusion/third-party accounting, full exclusion histogram, deterministic inventory digest, hashes of all row-level manifests, and the two controlling artifacts. The sensitive source `PROJECT_STATE.md` is not redistributed; the verifier binds its metadata hash/bytes to exactly one sensitive exclusion row. It recomputes every field and validates every required ledger cell rather than trusting documentation prose.

The release tree has 3,243 tracked files. [SHA256SUMS.txt](../manifests/SHA256SUMS.txt) has 3,242 data rows and covers every tracked file except itself, using SHA-256, byte count, and ordinal repository-relative path. The generated public payload remains indexed independently by [PUBLIC_FILE_MANIFEST.tsv](../manifests/PUBLIC_FILE_MANIFEST.tsv); guides, the review-directory boundary, the historical erratum, tests, and release machinery form the explicit overlay.

The locked controlling artifacts are:

- Master-R13: `paper/master_r13/main.pdf`, SHA-256 `A69E3096BAA1C0268E95B0992A8E4583E35E272A89666972E91195D643D591F8`.
- Candidate-C11: `paper/iclr2027_candidate_c11/main.pdf`, SHA-256 `A69E3096BAA1C0268E95B0992A8E4583E35E272A89666972E91195D643D591F8`.

## Dependency and interpretation boundary

Core verification requires Git and PowerShell. UTF-8 scanning uses the .NET runtime. PDF metadata and extracted-text inspection requires the Windows Python launcher (`py -3`) and `pypdf`; the scanner fails closed when that dependency is absent or inspection fails. No network access is used by the scanner, verifier, or tests.

PowerShell 7 and Windows PowerShell 5.1 are exercised on the release host. Path matching and checksum ordering are ordinal; tracked paths use `/` separators. The current index permits only regular-file mode `100644`; history rejects symlinks/submodules and permits regular blob modes only.

These checks establish repository-envelope consistency and the stated release-policy invariants. They do not establish peer review, an independent external-human audit, mathematical correctness, novelty, priority, acceptance, submission readiness, an OpenReview action, an arXiv posting, or a clean rebuild of the current paper. Author review and responsibility are recorded independently of these checks. All substantive main text ends on page 9 and page 10 starts non-counted material, but that layout fact is not a scientific or submission credential. Relative Markdown target existence is checked, but fragments are not semantically validated. PDF extraction is limited by what `pypdf` exposes; image-only or deliberately obfuscated content still requires human visual review. The public mirror lacks excluded current Appendix A/B, validation, and third-party style payloads, so the verifier does not claim a clean R13/C11 rebuild. Master-R12/Candidate-C10 are the immediate parent; Master-R11/Candidate-C9 and Master-R10/Candidate-C8 remain earlier preserved lineage.
