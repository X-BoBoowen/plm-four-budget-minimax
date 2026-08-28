# PLM-4B-EXTERNAL-HUMAN-AUDIT-H1 intake protocol

Freeze time: `2026-08-24T03:34:13.1947205+08:00`  
Freeze state: before creation of any H1 staging tree, archive, archive manifest, handoff audit, or human receipt.

## Controlling authority and fixed status

- PI decision: `ACCEPT PLM-4B-HUMAN-AUDIT-PACKAGE-H0 TERMINAL A — EXTERNAL INDEPENDENT REVIEW MAY BEGIN`.
- Formal status remains exactly `94% — CORRECTED CANDIDATE AND FULL PROOF SUPPLEMENT COMPLETE; INDEPENDENT HUMAN AUDIT PENDING`.
- H0 is closed. Its strategy directory and blind/reference/forms/sources/reproduction directories are immutable sources.
- Candidate-C1-R1, Master-R3, the canonical bibliography, and all named protected proof authorities remain immutable.

## H1 purpose and non-purpose

H1 may seal two role-specific blind first-pass archives, verify their provenance and anonymity, and establish blank intake records for future user-supplied genuine human files. H1 may not select, contact, employ, or impersonate auditors; conduct an AI substitute review; release reference-stage material; modify science; upload; submit; publish; or increase progress.

## Preregistered archive source whitelists

### Auditor M

- H0 anonymous manuscript PDF.
- H0 blind definitions, audit instructions, and all H1--H12 packet files.
- H0 blank Auditor M, credential/scope, and independence/conflict forms.
- H0 blind exact-check scripts.
- H0 BBM author PDF and BBM Crossref identity record.
- H0 neutral reproduction instructions: `REPRODUCE.md`, `ENVIRONMENT.md`, `EXPECTED_ARTIFACTS.md`, and `TEST_INTERPRETATION_LIMITS.md`.
- Frozen H1 human-input and individual-release rules.
- One generated relative-path payload manifest, excluded from its own row.

### Auditor S

- H0 anonymous manuscript PDF.
- H0 blind definitions, audit instructions, and packets H1 and H2.
- H0 blank Auditor S, credential/scope, and independence/conflict forms.
- Every file in H0 `blind_first_pass/source_material/`.
- Frozen H1 human-input and individual-release rules.
- One generated relative-path payload manifest, excluded from its own row.

No other source is authorized. In particular neither archive may contain any file from `reference_after_first_pass/`, H0 internal proof/source verdicts, old reviewer reports, decision/state logs, terminal records, chat material, author data, or local absolute paths.

## Archive path and manifest rules

- Every ZIP entry must be a normalized forward-slash relative path, must not begin with `/`, `\\`, a drive prefix, or `..`, and must not contain a parent-traversal segment.
- The archive must have no wrapper path that contains a user account, project root, or machine path.
- Each payload manifest row records archive path, SHA-256, byte size, frozen source-relative path, and source SHA-256.
- Each staged and extracted payload byte must match the frozen source. The generated manifest is separately hashed outside the archive.
- Each archive is created once after prerelease scans. An observed leak, forbidden inclusion, source mismatch, manifest mismatch, or extraction mismatch is terminal; it may not be silently repaired and reclassified as a pass.

## Required execution order

1. Reverify H0 and protected authorities.
2. Freeze all five H1 governance files and record their hashes.
3. Create blank ledgers and neutral handoff instructions.
4. Assemble and prerelease-scan M and S independently.
5. Seal each archive and compute archive/manifest SHA-256.
6. Freshly extract each archive into a new temporary directory.
7. Recheck entry paths, role isolation, reference exclusion, identity/absolute-path leakage, PDF metadata, blank forms, payload manifest, and frozen-source hashes.
8. Reverify H0 and protected artifacts.
9. Record one terminal; update `PROJECT_STATE.md` last; afterward use read-only operations only.

## Initial human and release state

- Genuine Auditor M input: `0`.
- Genuine Auditor S input: `0`.
- M reference-release gate: `CLOSED`.
- S reference-release gate: `CLOSED`.

