# Public snapshot verification report

## Scope

This release includes two independent PowerShell entry points:

- `tools/scan_sensitive_content.ps1` scans an explicit safe path set, a UTF-8 path-set file, or the Git-tracked path set for sensitive normalized file names and UTF-8/PDF content.
- `tools/verify_public_snapshot.ps1 -RepositoryRoot <path>` is the default publication gate. It verifies the current Git index, separately scans tracked working-tree bytes, and checks every commit reachable from `HEAD`.

For the current tree, the verifier enforces path safety and modes, archive/build/cache exclusions, the 100,000,000-byte ceiling, binary magic and exact binary-path admission, payload/ledger/metadata consistency, the all-tracked-file checksum envelope, controlling artifacts, relative release-document links, current status language, Candidate-C8 anonymity, required notices, per-file AI-review labels, the two exact historical text-control exceptions, and sensitive-content scans of both index and worktree views.

For reachable history, it checks each author and committer identity, every tree path/mode, every newly encountered path/blob pair, archive magic, file size, sensitive text and PDF metadata/text, Candidate-C8 anonymity, review labels, and complete release-manifest invariants whenever a historical tree carries a release snapshot. The `-InternalCurrentTreeOnly` switch omits the history walk and is reserved for controlled tree construction or diagnostics; it is not a publication certificate.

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

A clean-history clone-equivalent check uses an actual no-local clone in a unique path containing spaces, then runs the scanner, default verifier, and four suites in both shells. No Git configuration change is required:

```powershell
$freshRoot = Join-Path ([System.IO.Path]::GetTempPath()) ('public snapshot fresh ' + [guid]::NewGuid().ToString('N'))
git clone --quiet --no-local --single-branch --branch archive/public-snapshot-v1 . $freshRoot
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

The verifier suite runs 99 behavior tests. Its runtime mutations cover sensitive paths, emails, credentials and PDF metadata/text; archive suffixes and disguised archive magic; build intermediates, unsupported and unapproved binaries, the exact size boundary, path/mode hazards, index/worktree divergence, and redacted diagnostics. Release mutations cover public-manifest and checksum path/hash/byte equality, ledger schema and row fields, all required exclusion classes, removed and header-only ledgers, source totals, the exclusion histogram, inventory digest, freeze time, every locked manifest hash, controlling-artifact bindings, required documents/links/status qualifications, Candidate anonymity, per-file AI-review notices and transformation provenance, broad legacy binary admission, and unexpected or moved text-control bytes.

Two-commit history fixtures prove that a clean successor cannot hide unsafe ancestor content, an invalid ancestor author/committer identity, or a partial historical release envelope whose retained manifest is byte-identical to the current one. Exporter suites separately cover deterministic AI-review banners, combined sanitization without duplicate notices, source/public byte and hash provenance, snapshot metadata generation, source freeze/count/byte locks, destination authentication, path/collision rules, executable-derivative validity, source immutability, and rerun determinism.

## Binding snapshot and release envelope

[SNAPSHOT_METADATA.json](../manifests/SNAPSHOT_METADATA.json) is the binding machine-readable record for the authoritative freeze, source totals, public/exclusion/third-party accounting, full exclusion histogram, deterministic inventory digest, hashes of all row-level manifests, and the two controlling artifacts. The verifier recomputes every field and validates every required ledger cell rather than trusting documentation prose.

The release tree has 3,073 tracked files. [SHA256SUMS.txt](../manifests/SHA256SUMS.txt) has 3,072 data rows and covers every tracked file except itself, using SHA-256, byte count, and ordinal repository-relative path. The generated public payload remains indexed independently by [PUBLIC_FILE_MANIFEST.tsv](../manifests/PUBLIC_FILE_MANIFEST.tsv); guides, the review-directory boundary, the historical erratum, tests, and release machinery form the explicit overlay.

The locked controlling artifacts are:

- Master-R10: `paper/master_r10/main.pdf`, SHA-256 `02A2E29B82CEE800CC235BE03A72F59A19678E927BE07FE59C6D3D8C679DD3FD`.
- Candidate-C8: `paper/iclr2027_candidate_c8/main.pdf`, SHA-256 `5A6A0952BEE0EFEFC01A95B6F24763D190414ED36950C03440C99CF381651330`.

## Dependency and interpretation boundary

Core verification requires Git and PowerShell. UTF-8 scanning uses the .NET runtime. PDF metadata and extracted-text inspection requires the Windows Python launcher (`py -3`) and `pypdf`; the scanner fails closed when that dependency is absent or inspection fails. No network access is used by the scanner, verifier, or tests.

PowerShell 7 and Windows PowerShell 5.1 are exercised on the release host. Path matching and checksum ordering are ordinal; tracked paths use `/` separators. The current index permits only regular-file mode `100644`; history rejects symlinks/submodules and permits regular blob modes only.

These checks establish repository-envelope consistency and the stated release-policy invariants. They do not establish peer review, an independent human audit, mathematical correctness, novelty, priority, acceptance, submission readiness, or a clean rebuild of the current paper. Relative Markdown target existence is checked, but fragments are not semantically validated. PDF extraction is limited by what `pypdf` exposes; image-only or deliberately obfuscated content still requires human visual review. The public mirror lacks excluded current build inputs and third-party payloads, so the verifier does not claim a clean current-paper rebuild.
