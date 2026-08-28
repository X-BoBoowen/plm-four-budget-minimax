# Archive whitelists and role README templates

All archive paths use forward slashes. Each list is exclusive.

## Auditor M payload

- `README.md` from the exact M template below by D10.
- `manuscript/anonymous_manuscript.pdf` from H0 blind root.
- `guides/DEFINITIONS_AND_SYMBOLS.md`, `guides/AUDIT_INSTRUCTIONS.md`.
- `packets/` containing all twelve H0 H1--H12 packet files.
- `forms/AUDITOR_M_FORM.md`, `forms/AUDITOR_CREDENTIAL_SCOPE.md`, `forms/INDEPENDENCE_AND_CONFLICT_FORM.md`.
- `sources/bartlett_bousquet_mendelson_author_version.pdf`, `sources/crossref_bartlett_2005.json`.
- `reproduction/ENVIRONMENT_PORTABLE.md` derived from H0 `audit/reproduction/ENVIRONMENT.md`.
- `reproduction/REPRODUCE.md`, `reproduction/EXPECTED_ARTIFACTS.md`, `reproduction/TEST_INTERPRETATION_LIMITS.md` copied from H0.
- `checks/` containing all eight H0 blind exact/source-integrity scripts.
- Generated `MANIFEST.tsv`, `PROVENANCE.tsv`, `REPLACEMENTS.tsv`.

## Auditor S payload

- `README.md` from the exact S template below by D10.
- `manuscript/anonymous_manuscript.pdf` from H0 blind root.
- `guides/DEFINITIONS_AND_SYMBOLS.md`, `guides/AUDIT_INSTRUCTIONS.md`.
- `packets/H1_MODEL_M1_Q1_MAIN.md`, `packets/H2_BBM_TRANSFER.md`.
- `forms/AUDITOR_S_FORM.md`, `forms/AUDITOR_CREDENTIAL_SCOPE.md`, `forms/INDEPENDENCE_AND_CONFLICT_FORM.md`.
- `sources/` containing every file from H0 `audit/blind_first_pass/source_material/`.
- Generated `MANIFEST.tsv`, `PROVENANCE.tsv`, `REPLACEMENTS.tsv`.

No reference-stage, decision/state, internal review, H0/H1 terminal, internal source/collision verdict, chat, or author-identity file is allowed.

## Exact M README template

<!-- M_README_BEGIN -->
PORTABLE EXTERNAL-HANDOFF DERIVATIVE — NOT AN AUTHORITATIVE PROJECT SOURCE

# Auditor M blind first pass

This archive is for independent mathematical correctness review. Begin with `manuscript/anonymous_manuscript.pdf`, then read `guides/DEFINITIONS_AND_SYMBOLS.md`, `guides/AUDIT_INSTRUCTIONS.md`, and all files in `packets/`. Give special attention to the BBM Theorem 2.1 transfer; equations (B.18), (B.20), (B.29), and (B.30); selector/fallback/tail integration/Q1 lift; q/P/O/ab/M lower bounds; all-n closure; and end-to-end assembly.

Use the blank M, credential, and independence forms in `forms/`. Return your genuine identity, competence statement, independence declaration, dated H1--H12 verdicts, independent derivations or first failed steps, precise page/equation issue list, overall PASS/CONDITIONAL PASS/FAIL, and verifiable authentication. Do not consult any reference-stage material or another auditor's opinion during this first pass.

For supporting checks, read `reproduction/ENVIRONMENT_PORTABLE.md`, `reproduction/REPRODUCE.md`, `reproduction/EXPECTED_ARTIFACTS.md`, and `reproduction/TEST_INTERPRETATION_LIMITS.md`; scripts are under `checks/`. Automated checks do not replace proof review. `MANIFEST.tsv`, `PROVENANCE.tsv`, and `REPLACEMENTS.tsv` describe archive bytes and portable derivation.
<!-- M_README_END -->

## Exact S README template

<!-- S_README_BEGIN -->
PORTABLE EXTERNAL-HANDOFF DERIVATIVE — NOT AN AUTHORITATIVE PROJECT SOURCE

# Auditor S blind first pass

This archive is for independent model, source, attribution, novelty-language, and closest-work review. Begin with `manuscript/anonymous_manuscript.pdf`, then read the two assigned packets and the raw records in `sources/`. Check M1/Q1 and the fixed-variance model, source-theorem containment, BBM, Gu et al., TAME and every cited primary work, native ab/M proof attribution, claim restraint, and possible theorem-level collision.

Use the blank S, credential, and independence forms in `forms/`. Return your genuine identity, competence statement, independence declaration, the exact versions and locators actually checked, determinations on model containment/attribution/novelty/collision, a dated precise issue list, overall PASS/CONDITIONAL PASS/FAIL, and verifiable authentication. Do not consult any reference-stage material or another auditor's opinion during this first pass.

`MANIFEST.tsv`, `PROVENANCE.tsv`, and `REPLACEMENTS.tsv` describe archive bytes. Source author names, titles, DOI/arXiv identifiers, and public source metadata are legitimate bibliographic evidence and are not project identity.
<!-- S_README_END -->

