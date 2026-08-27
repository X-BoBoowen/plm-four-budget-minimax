# Public Research Archive Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build, document, verify, commit, and publish the largest safe first-party snapshot of the PLM four-budget minimax research project.

**Architecture:** Treat the internal project as a read-only source and the Git repository as a derived public mirror. A policy-driven exporter classifies every source file, copies or sanitizes eligible first-party material, records exclusions, and produces hash manifests; independent verification then blocks publication on third-party payloads, sensitive content, unsafe paths, oversized files, unresolved links, or controlling-artifact drift.

**Tech Stack:** PowerShell 7/Windows PowerShell-compatible scripts, Git, Markdown, LaTeX source, SHA-256 manifests.

**Spec:** `docs/superpowers/specs/2026-08-27-public-archive-design.md`

## Global Constraints

- The internal research project is read-only throughout export.
- Master-R10 SHA-256 is `02A2E29B82CEE800CC235BE03A72F59A19678E927BE07FE59C6D3D8C679DD3FD`.
- Candidate-C8 SHA-256 is `5A6A0952BEE0EFEFC01A95B6F24763D190414ED36950C03440C99CF381651330`.
- Formal progress is 92%; 95% remains a non-adopted recommendation.
- First-party code uses MIT; prose and manuscript content remain all rights reserved.
- No third-party full text, ZIP, closed reference payload, private identity, local absolute path, cache, temporary tree, or build intermediate may enter Git history.
- The public repository must not be linked from an anonymous ICLR submission.
- No commit may contain a known unsafe file even transiently.

---

### Task 1: Define and test the public-archive policy

**Files:**
- Create: `.gitignore`
- Create: `tools/public_archive_policy.json`
- Create: `tests/public_archive_policy.tests.ps1`
- Create: `manifests/CONTROLLING_ARTIFACTS.tsv`

**Interfaces:**
- Consumes: a source root supplied through the `PLM_INTERNAL_ROOT` environment variable.
- Produces: a machine-readable policy with included roots, text extensions, path exclusions, file exclusions, allowed milestone binaries, sensitive-pattern classes, and controlling hashes.

- [ ] **Step 1: Write the policy test before the policy implementation**

The test creates a disposable fixture containing representative allowed and forbidden paths, then loads `tools/public_archive_policy.json` and asserts that:

```powershell
$mustInclude = @(
  'strategy/example.md',
  'theory/proof.tex',
  'validation/check.py',
  'literature/references.bib'
)
$mustExclude = @(
  'tmp/source.pdf',
  'audit/handoff/example.zip',
  'validation/__pycache__/check.pyc',
  'paper/build/main.aux',
  'literature/paper.pdf'
)
```

The test exits nonzero when any representative path is misclassified.

- [ ] **Step 2: Run the test and confirm the missing policy fails**

Run:

```powershell
pwsh -NoProfile -File tests/public_archive_policy.tests.ps1
```

Expected: nonzero exit because `tools/public_archive_policy.json` does not yet exist.

- [ ] **Step 3: Add the minimal policy**

The JSON policy must explicitly define:

```json
{
  "included_roots": ["audit", "docs", "ideas", "literature", "paper", "programs", "review", "strategy", "tests", "theory", "validation"],
  "included_root_files": ["CLAIM_LEDGER.md", "DECISION_LOG.md", "LESSONS_FROM_G07.md", "PROJECT_STATE.md", "RESEARCH_CHARTER.md", "RESEARCH_QUESTION.md"],
  "text_extensions": [".bib", ".csv", ".json", ".md", ".ps1", ".py", ".tex", ".tsv", ".txt"],
  "always_excluded_extensions": [".aux", ".blg", ".fls", ".fdb_latexmk", ".log", ".out", ".pyc", ".synctex.gz", ".toc", ".zip"],
  "maximum_file_bytes": 99000000
}
```

Path exclusions must cover temporary, cache, staging, fresh-extraction, rendered-page, handoff, reference-closed, and discarded-build directories. PDF/image inclusion must be exact-path or exact-directory allowlisting rather than extension-wide inclusion.

- [ ] **Step 4: Add controlling-artifact rows**

`manifests/CONTROLLING_ARTIFACTS.tsv` must contain role, repository-relative source path, SHA-256, and publication status for Master-R10 and Candidate-C8.

- [ ] **Step 5: Run the policy test**

Run:

```powershell
pwsh -NoProfile -File tests/public_archive_policy.tests.ps1
```

Expected: `PASS` and exit code 0.

- [ ] **Step 6: Commit the policy boundary**

```powershell
git add .gitignore tools/public_archive_policy.json tests/public_archive_policy.tests.ps1 manifests/CONTROLLING_ARTIFACTS.tsv
git diff --cached --check
git commit -m "chore: define public archive policy"
```

---

### Task 2: Implement the exporter with provenance and exclusion accounting

**Files:**
- Create: `tools/build_public_snapshot.ps1`
- Create: `tests/build_public_snapshot.tests.ps1`
- Generate: `manifests/PUBLIC_FILE_MANIFEST.tsv`
- Generate: `manifests/EXCLUSION_LEDGER.tsv`
- Generate: `manifests/THIRD_PARTY_LEDGER.tsv`

**Interfaces:**
- Consumes: `-SourceRoot`, `-DestinationRoot`, and `tools/public_archive_policy.json`.
- Produces: copied or sanitized public files plus deterministic TSV ledgers; never deletes or rewrites the source.

- [ ] **Step 1: Write exporter fixture tests**

The tests must prove:

1. allowed first-party text is copied;
2. source-root and user-profile paths become stable placeholders;
3. the source and public hashes are both recorded for sanitized derivatives;
4. third-party PDFs and ZIPs are excluded;
5. exact duplicate payloads are represented once unless an allowlisted provenance path requires preservation;
6. excluded sensitive paths are recorded by category without reproducing secret text;
7. rerunning the exporter produces byte-identical manifests.

- [ ] **Step 2: Run the tests and confirm the missing exporter fails**

```powershell
pwsh -NoProfile -File tests/build_public_snapshot.tests.ps1
```

Expected: nonzero exit because `tools/build_public_snapshot.ps1` does not yet exist.

- [ ] **Step 3: Implement deterministic classification**

The exporter must normalize relative paths to `/`, sort paths ordinally, compute SHA-256 before classification, and emit one terminal classification for every source file:

```text
PUBLIC_BYTE_IDENTICAL
PUBLIC_SANITIZED_DERIVATIVE
EXCLUDED_THIRD_PARTY
EXCLUDED_ARCHIVE
EXCLUDED_CACHE_OR_TEMP
EXCLUDED_BUILD_INTERMEDIATE
EXCLUDED_DUPLICATE
EXCLUDED_SENSITIVE
EXCLUDED_UNSUPPORTED_BINARY
```

- [ ] **Step 4: Implement conservative sanitization**

For eligible text only, replace the provided source root, Windows user-profile paths, and POSIX home paths with explicit placeholders. Do not rewrite mathematical content, scientific terminal labels, result classifications, or hashes. Record every transformation class in the public manifest.

- [ ] **Step 5: Implement manifest generation**

`PUBLIC_FILE_MANIFEST.tsv` fields:

```text
public_path	source_relative_path	source_sha256	public_sha256	bytes	publication_class	transformation
```

`EXCLUSION_LEDGER.tsv` fields:

```text
source_relative_path	source_sha256	bytes	exclusion_class	reason
```

`THIRD_PARTY_LEDGER.tsv` fields:

```text
source_relative_path	source_sha256	bytes	public_locator	disposition
```

- [ ] **Step 6: Run exporter tests twice**

```powershell
pwsh -NoProfile -File tests/build_public_snapshot.tests.ps1
pwsh -NoProfile -File tests/build_public_snapshot.tests.ps1
```

Expected: both runs pass and deterministic-hash assertions match.

- [ ] **Step 7: Commit the exporter**

```powershell
git add tools/build_public_snapshot.ps1 tests/build_public_snapshot.tests.ps1
git diff --cached --check
git commit -m "feat: add deterministic public snapshot exporter"
```

---

### Task 3: Build and triage the maximal first-party snapshot

**Files:**
- Modify: `tools/public_archive_policy.json`
- Generate: the public mirror under the preserved research roots
- Generate: `manifests/PUBLIC_FILE_MANIFEST.tsv`
- Generate: `manifests/EXCLUSION_LEDGER.tsv`
- Generate: `manifests/THIRD_PARTY_LEDGER.tsv`

**Interfaces:**
- Consumes: the frozen internal project and exporter.
- Produces: a complete classified snapshot with zero unclassified files.

- [ ] **Step 1: Set the source root outside Git configuration**

Set `PLM_INTERNAL_ROOT` in the current process only. Do not write its value into repository files, logs, or Git configuration.

- [ ] **Step 2: Verify the controlling source artifacts before copying**

```powershell
(Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $env:PLM_INTERNAL_ROOT 'paper/master_r10/main.pdf')).Hash
(Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $env:PLM_INTERNAL_ROOT 'paper/iclr2027_candidate_c8/main.pdf')).Hash
```

Expected: exact matches to the two hashes in Global Constraints.

- [ ] **Step 3: Run a dry classification**

```powershell
pwsh -NoProfile -File tools/build_public_snapshot.ps1 -SourceRoot $env:PLM_INTERNAL_ROOT -DestinationRoot (Get-Location).Path -DryRun
```

Expected: zero unclassified files; no destination research file created.

- [ ] **Step 4: Review every binary inclusion and exclusion class**

Inspect all PDF, PNG, SVG, style, font, executable, archive, and extensionless files. Add only path-specific, evidence-backed first-party inclusions. Keep third-party or uncertain material excluded.

- [ ] **Step 5: Run the real export**

```powershell
pwsh -NoProfile -File tools/build_public_snapshot.ps1 -SourceRoot $env:PLM_INTERNAL_ROOT -DestinationRoot (Get-Location).Path
```

Expected: all included roots copied or sanitized; all manifests generated; source tree unchanged.

- [ ] **Step 6: Independently compare source hashes and timestamps**

Recompute the internal project tree hash inputs used by the controlling terminal and confirm no internal file was modified by export.

- [ ] **Step 7: Commit the archive snapshot**

```powershell
git add audit docs ideas literature paper programs review strategy tests theory validation manifests tools/public_archive_policy.json
git diff --cached --check
git commit -m "archive: add sanitized first-party research snapshot"
```

---

### Task 4: Write bilingual public documentation and artifact maps

**Files:**
- Create: `README.md`
- Create: `README.zh-CN.md`
- Create: `PUBLICATION_STATUS.md`
- Create: `CONTENT_RIGHTS.md`
- Create: `THIRD_PARTY_NOTICE.md`
- Create: `docs/PROJECT_OVERVIEW.md`
- Create: `docs/SCIENTIFIC_RESULT.md`
- Create: `docs/FILE_MAP.md`
- Create: `docs/RESEARCH_TIMELINE.md`
- Create: `docs/DECISION_AND_PHASE_MAP.md`
- Create: `docs/MANUSCRIPT_VERSION_MAP.md`
- Create: `docs/THEOREM_AND_PROOF_INDEX.md`
- Create: `docs/VALIDATION_AND_AUDIT_INDEX.md`
- Create: `docs/REPRODUCIBILITY.md`
- Create: `docs/AI_ASSISTANCE_AND_AUDIT_STATUS.md`
- Create: `docs/PUBLIC_RELEASE_POLICY.md`

**Interfaces:**
- Consumes: the public snapshot, decision log, project state, manifests, theorem/proof files, validation reports, and manuscript version tree.
- Produces: a navigable English primary entry, complete Chinese counterpart, and detailed technical maps.

- [ ] **Step 1: Generate a documentation evidence table**

Before writing prose, extract controlling paths, hashes, terminal states, manuscript lineage, theorem locators, test counts, and audit classifications into a private working table. Every public factual claim must trace to a public file or manifest row.

- [ ] **Step 2: Write the English README**

It must lead with:

- research question;
- current theorem at a high level;
- genuinely new O/P necessity result;
- inherited TAME upper and `q+AB+M` lower structure;
- current manuscript links;
- formal 92% status and submission-audit boundary;
- quick navigation and reproducibility entry points.

- [ ] **Step 3: Write the full Chinese README counterpart**

Preserve every material claim, warning, link, and next step from the English README. Do not merely summarize it.

- [ ] **Step 4: Write the detailed maps**

Each map must explain both purpose and location. `FILE_MAP.md` provides top-level and high-value directory mapping; theorem, manuscript, validation, audit, and phase maps provide exact file links and status.

- [ ] **Step 5: Write licensing, publication, AI, and third-party notices**

The notices must distinguish MIT-licensed code from all-rights-reserved prose, AI red-team evidence from human peer review, and public bibliographic metadata from excluded third-party payloads.

- [ ] **Step 6: Review documentation against status claims**

Search for inaccurate claims including `95%` presented as adopted, `peer reviewed`, `submission ready`, `accepted`, `first`, `priority`, `collision-free`, or AI audit presented as human review. Each occurrence must be either removed or explicitly qualified.

- [ ] **Step 7: Commit public documentation**

```powershell
git add README.md README.zh-CN.md PUBLICATION_STATUS.md CONTENT_RIGHTS.md THIRD_PARTY_NOTICE.md docs
git diff --cached --check
git commit -m "docs: add bilingual research archive guide"
```

---

### Task 5: Add independent public-tree verification

**Files:**
- Create: `tools/scan_sensitive_content.ps1`
- Create: `tools/verify_public_snapshot.ps1`
- Create: `tests/verify_public_snapshot.tests.ps1`
- Generate: `manifests/SHA256SUMS.txt`
- Create: `docs/VERIFICATION_REPORT.md`

**Interfaces:**
- Consumes: the completed public working tree and manifests.
- Produces: deterministic checksums and a nonzero exit on any publication blocker.

- [ ] **Step 1: Write verification mutation tests**

Fixtures must be rejected when they contain:

- a Windows absolute path;
- a POSIX home path;
- a private email address;
- a GitHub/OpenAI/AWS credential-shaped token;
- a ZIP or LaTeX intermediate;
- a third-party PDF outside the exact allowlist;
- a file at or above 100 MB;
- a missing or mismatched manifest row;
- a broken relative Markdown link;
- an unqualified 95% or peer-review claim.

- [ ] **Step 2: Run tests and confirm the missing verifier fails**

```powershell
pwsh -NoProfile -File tests/verify_public_snapshot.tests.ps1
```

- [ ] **Step 3: Implement the sensitive-content scanner**

The scanner reports category, public relative path, line number, and a redacted preview. It must never print complete credential-like values.

- [ ] **Step 4: Implement the public snapshot verifier**

The verifier checks policy, file types, size, hashes, controlling artifacts, manifest coverage, relative links, Git author email, status-language constraints, and sensitive-scan results.

- [ ] **Step 5: Run mutation and full-tree verification**

```powershell
pwsh -NoProfile -File tests/verify_public_snapshot.tests.ps1
pwsh -NoProfile -File tools/verify_public_snapshot.ps1 -RepositoryRoot (Get-Location).Path
```

Expected: all mutations rejected and the real tree passes with zero blockers.

- [ ] **Step 6: Generate final checksums and report**

Generate `manifests/SHA256SUMS.txt` from every tracked file except the checksum file itself, then rerun the verifier from a fresh clone-equivalent copy.

- [ ] **Step 7: Commit verification assets**

```powershell
git add tools/scan_sensitive_content.ps1 tools/verify_public_snapshot.ps1 tests/verify_public_snapshot.tests.ps1 manifests/SHA256SUMS.txt docs/VERIFICATION_REPORT.md
git diff --cached --check
git commit -m "chore: add public archive verification"
```

---

### Task 6: Final Git and GitHub publication gate

**Files:**
- Verify: all tracked repository files
- Verify: Git history, remote, branch, and author identity

**Interfaces:**
- Consumes: a clean, verified local repository.
- Produces: the public `main` branch at `X-BoBoowen/plm-four-budget-minimax`.

- [ ] **Step 1: Verify repository state**

```powershell
git status --short
git log --oneline --decorate --max-count=10
git remote -v
git config user.name
git config user.email
```

Expected: clean working tree, `origin` points to the intended repository, and the local email is a GitHub noreply identity.

- [ ] **Step 2: Verify tracked-file safety independently**

Run the full verifier against `git ls-files`, not only the working directory, and confirm zero ignored unsafe files are staged or tracked.

- [ ] **Step 3: Recreate and verify a fresh local clone**

Clone the local repository into a new temporary directory, rerun checksum verification, sensitive scanning, link checking, and public tests there.

- [ ] **Step 4: Push the main branch**

```powershell
git push -u origin main
```

If authentication requires user interaction, stop only at that credential boundary and report the exact Git credential action required. Do not weaken security or embed a token in a remote URL.

- [ ] **Step 5: Verify the public remote**

Confirm the remote commit SHA equals local `HEAD`, the README renders, key links resolve, no excluded file is visible, and Candidate-C8/Master-R10 download hashes match the manifest.

- [ ] **Step 6: Record the publication handoff**

Report the repository URL, pushed commit SHA, included/excluded counts and bytes, controlling artifact hashes, verification result, and any remaining submission-readiness boundary.

---

## Plan Self-Review

- Every design requirement maps to a task above.
- The source is read-only and the public mirror is independently generated.
- Publication safety is enforced before every Git commit containing archive data and again before push.
- The plan does not require or expose a private local source path in tracked files.
- Third-party content is represented by metadata and hashes, never copied payloads.
- The 92% formal state and non-adopted 95% recommendation remain distinct.
- No step treats AI review as independent human peer review.
