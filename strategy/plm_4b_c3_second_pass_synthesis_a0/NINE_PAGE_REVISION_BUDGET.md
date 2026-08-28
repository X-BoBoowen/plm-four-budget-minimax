# Nine-page budget for a future P1 revision

Status: design only. Candidate-C3 and Master-R5 remain unchanged in A0.

## Invariants

- Substantive conference main text remains at most nine pages under the unmodified ICLR template.
- No smaller font, margin change, spacing hack, or readability loss.
- The complete technical master is not shortened to fit the conference cut.
- Key access assumptions and theorem differentials remain in the main text.
- Appendix-only changes are limited to the Walsh definition and optional inherited-component labels.

## Line-neutral revision ledger

| Main-text location | Proposed P1 content | Gross cost | Matching deletion/compression | Net budget |
|---|---|---:|---|---:|
| Abstract, p. 1 | replace “treatment-variance envelope” with “conditionally constant treatment-residual variance envelope”; replace lower summary with explicit “different legal pairs; not one-pair simultaneous hardness” | 0–1 line | tighten the final nonclaim sentence without deleting any boundary | 0 |
| Introduction/Theorem 1, pp. 1–3 | replace first “strict interior” use by “lower-endpoint slack (interior) stratum” and define the term once | 0 | wording substitution | 0 |
| Lower assembly, p. 6 | put “maximum across possibly different pairs, not simultaneous hardness” in the first sentence rather than after the component display | 1 line | remove the later duplicate sentence at current `main.tex:272` | 0 or saving 1 |
| Interpretation, p. 7 | add a 4–5 line operational example: approximation guarantee plus finite-class/local-complexity certificate supplies conservative public budgets; these are not realized errors | 5 lines | compress the duplicate dependency-audit/M1-boundary prose at current `main.tex:326–340` by 5–6 lines while retaining standard-Borel/countable access | 0 or saving 1 |
| Claim-boundary audit, p. 8 | retain pair-specific/known-budget/different-pair/algorithmic boundaries in a compact four-row table | 0 new | merge six current rows and delete prose that repeats Table 1, saving 8–10 lines | saving 8–10 |
| Prior-work section/Table 5, p. 9 | replace generic Jin citation by two compact theorem rows: B.1 fixed-pilot coefficient quantile; 7.5 anchored ECC quantile; retain Gu A.1 and TAME (3.7) | 6–8 lines | merge current “directional necessity” into Gu row; remove repeated inheritance sentences at `main.tex:457–464` already encoded by the table, saving 5–7 lines | +1 to +3 |
| Prior-work conclusion, p. 9 | add a 3–4 line exact COLT boundary sentence | 4 lines | compress the current eight-item open list at `main.tex:466–475` into one semicolon sentence, saving 4–5 lines | 0 or saving 1 |

Expected aggregate: at least 3 spare lines before formatting, with all new main-text obligations present. The future revision must compile to confirm; this ledger is not permission to let the main text spill to page 10.

## Appendix/source-only items

1. Appendix C first Walsh construction: insert the exact uniform finite-group convention; D–F reference it. Main-page cost `0`.
2. Optional Appendix E/F opening labels: “native proof of inherited component.” Main-page cost `0`.
3. Final source release: include `figures/+generate_theory_summary.py` and run instruction. PDF-page cost `0`.

## Content that may not be displaced to the appendix

- pair-specific Q1 order;
- different-pair lower interpretation;
- known-budget/represented-class access;
- constant-variance/shared-envelope scope;
- Jin/Gu/TAME theorem differential;
- exact COLT residual boundary;
- expected-L1 and no adaptation/computation/causal claims.

## Conference/master relationship

The future full master must preserve all technical proofs and source attributions. The conference cut may compress exposition only. Any scientific change discovered during revision stops P1 and returns to PI adjudication; it may not be hidden as page-budget editing.
