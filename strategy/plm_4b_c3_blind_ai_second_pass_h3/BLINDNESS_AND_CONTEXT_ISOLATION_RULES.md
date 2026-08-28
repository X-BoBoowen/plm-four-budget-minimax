# H3 blindness and context-isolation rules

Freeze time: `2026-08-24 22:08:13 +08:00`

## Common payload rules

- The only manuscript is a byte-identical copy of Candidate-C3 at `manuscript/anonymous_manuscript.pdf`.
- No Master, Candidate-C1/C2, source tree, correction file, prior review, internal state, terminal, progress value, expected verdict, answer key, or reference-stage file is permitted.
- Every package root contains `AI_OR_HUMAN_REVIEW_NOTICE.md`, `README.md`, `MANUSCRIPT_HASH.txt`, and `PACKAGE_MANIFEST.tsv`.
- Review forms contain headings and empty fields only. Instructions may identify audit questions but may not suggest an answer.
- M, S, and G have independent staging, manifests, provenance, scans, ZIP creation, and fresh extraction.

## Role whitelists

### M

May contain the anonymous manuscript; neutral mathematical-audit guide; blank identity/model/independence declaration; blank issue ledger; blank theorem-by-theorem verdict form; the BBM primary source; and neutral proof-locator questions. No prior result or expected derivation is allowed.

The neutral questions cover: fixed `B_G` theorem field and outer uniformity; conditional independence; Lemma 5 finite shells; joint localization; O/R upper branches; q/P/O/ab/M lower families; max-to-sum assembly; saturation; all-n, zero-budget, and measurability boundaries.

### S

May contain the anonymous manuscript; the ten frozen primary full texts; blank source/version/theorem-field table; blank collision log; blank contribution/prior-work matrix; blank significance form; blank identity/model/independence declaration; and neutral model/quantifier/assumption instructions.

The reviewer independently checks the Gu–Yin–Cai–Fan `q+AB+M` result, TAME upper architecture, possible O/P direct or routine collision, the `B_G` field in closest-work comparison, exact budgets, pair-specific Borel access, fixed variance, and ICLR significance.

### G

Strict minimum: anonymous manuscript, neutral general instructions, blank ICLR-style review form, blank technical issue log, blank novelty/citation log, blank expertise/conflict/model declaration, return checklist, notice, manifest, and manuscript hash. No specialist packets, source bundle, proof audit, history, defect list, expected score, or reference-stage material.

## External-instance isolation

The user must send M, S, and G to three new, mutually isolated conversations, preferably using different models or providers. No instance receives project chats, prior reports, correction summaries, or another reviewer’s output. One session may not serve multiple roles. Returned model declarations and full outputs must be preserved without project-AI rewriting.

## Fatal leakage

Any old manuscript, Master, correction history, prior verdict, project identity, local-machine identity/path, hidden/cache/temp entry, path traversal, reference-stage material, nonblank answer, or role-crossing specialist content selects Terminal B.
