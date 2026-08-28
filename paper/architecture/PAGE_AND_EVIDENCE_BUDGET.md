# Page and Evidence Budget

Status: `ICLR 2027 OFFICIAL-RULE-AWARE ARCHITECTURE; NO MANUSCRIPT PROSE`.

## Official target-cycle constraints

The target is ICLR 2027. The official author guidelines state:

- submission main text: at most `9` pages;
- references: excluded from the page limit, with unlimited bibliography pages;
- appendices: unlimited after the bibliography, but reviewers are not required
  to read them;
- double blind: author identity must not appear in main or supplementary text;
- supplementary text: preferably in the same file after references, clearly
  marked as appendix; other supplemental material is encouraged but optional;
- required AI-use statement: outside the page limit;
- a short reproducibility statement is encouraged and outside the page limit.

Official sources:

- `https://iclr.cc/Conferences/2027/AuthorGuidelines`
- `https://iclr.cc/Conferences/2027/CallForPapers`
- `https://iclr.cc/Conferences/2027/ReviewerGuidelines`

Therefore A0 uses one `9`-page layout, not a symbolic or prior-cycle guess.

## Main-text budget

| Component | Pages | Approx. words | Paragraphs / objects | Required theorem/evidence/citation | Reader question | First compression | Never delete |
|---|---:|---:|---:|---|---|---|---|
| Title + abstract reserve | 0.45 | 180–220 later | title + one abstract block | controlling argument; Main Thm. 1 | relevance/finding | shorten background | exact M1 scope and capacity finding |
| 1. Introduction | 1.05 | 650–725 | exactly 5 paragraphs | Gu A.1; TAME; anchored lower ancestors; bounded contributions | 1–5 | remove secondary motivation examples | I3 attribution, I4 finding, I5 limits |
| 2. Problem setup | 1.15 | 650–750 | 5–6 paragraphs + 2 displays | PLM, four budgets, minimax order, M1, known-budget interface | trust/boundary | move envelope constants to App. A | budgets, M1, quantifier order, known-budget scope |
| 3. Main characterization | 1.45 | 700–800 | 6 paragraphs + Main Thm. 1 + regime table | full law, phase switches, polynomial rays, thickening | finding/meaning | move secondary dominance rays to App. H | threshold laws, theorem, one polynomial ray, non-implications |
| 4. Capacity mechanism | 2.35 | 1,050–1,200 | 8–9 paragraphs + Thms. 2–3 + Fig. 1 | O/P native families, information barrier, P non-symmetry | trust/meaning | shorten master-kernel algebra | both construction roadmaps, native membership, P variance obligation |
| 5. Matching upper | 0.70 | 325–400 | 3 paragraphs + Thm. 4/Lemma 5 | TAME attribution, measurable O/R, selector/fallback, `W asymp X` | closure/reuse | remove tuning descriptions | first-sentence TAME cession and upper theorem scope |
| 6. Related work | 1.00 | 500–600 | 5 grouped paragraphs + Table 1 | DML, SA lower, TAME, complexity, Gu bracket | attribution/novelty | move adjacent work to appendix notes | strongest Gu/TAME/Jin/BKW comparisons |
| 7. Discussion/limitations | 0.55 | 250–325 | 3 paragraphs | known budgets, M1, PLM specificity, revision risk | meaning/boundary | shorten future-work examples | no-adaptation/M1/source-recheck limits |
| Layout/float safety reserve | 0.30 | none | protects 9-page cap | desk-reject avoidance | — | consume only after final render | retain at least 0.15 until final layout |
| **Total** | **9.00** | **about 4,300–5,000** |  |  |  |  |  |

The lower-mechanism section receives more than three times the main-text space
of the upper section. Background plus related work remains below the space used
for Main Theorem 1 and the two lower mechanisms.

## Float budget

- Figure 1: `0.45–0.55` page inside Section 4.
- Main regime table: `0.25–0.35` page inside Section 3.
- Table 1 prior-work matrix: `0.40–0.50` page inside Section 6.
- Figure 2: appendix by default; it may enter the main text only by replacing,
  not adding to, another float and without using the safety reserve below
  `0.15` page.

## Appendix evidence budget

Page count is unlimited but review dependence is not. Target ranges are for
discipline, not a formal limit.

| Appendix | Target pages | Required content | Main-text dependency allowed? |
|---|---:|---|---|
| A. Notation/M1/quantifiers | 2–3 | full measurability construction, envelopes, public interface | details only; M1 itself remains main text |
| B. Main assembly | 1–2 | theorem dependency graph and source import boundary | no new claim |
| C. Complete upper | 7–10 | initial fits, O/R calibration/oracles, fallback, tails, constant DAG | proof detail only |
| D. O lower | 4–6 | legal family, HCS, kernels, TV, small-sample branches | full proof; statement/roadmap main text |
| E. P lower | 5–7 | distinct legality, variance safety, kernels, TV | full proof; distinct obligation main text |
| F. Lower combination | 1–2 | source citation boundary and max-to-sum logic | short logic already main theorem roadmap |
| G. Algebra | 2–3 | six regimes, constants for V/W | detailed cases only |
| H. Thickening/rays | 2–3 | positive unused budgets and dominance slices | one thickening/ray remains main text |
| I. Audits | 2–4 | boundary/counterexample/proof audit tables | no essential theorem step hidden here |

## Compression order

1. Delete secondary examples and adjacent-work detail.
2. Move Figure 2 and nonessential dominance slices to Appendix H.
3. Compress upper proof roadmap and algebra discussion.
4. Shorten Discussion future-work language.

Never compress away TAME attribution, M1, known budgets, the two truncation
laws, O/P native evidence, the polynomial ray, or positive-thickness scope.
