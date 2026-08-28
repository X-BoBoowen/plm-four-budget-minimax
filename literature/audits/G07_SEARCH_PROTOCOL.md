# G07 Terminal Search Protocol

**Frozen:** 2026-08-08, before Phase 1.6 searches. This protocol defines defensible saturation; it does not claim absolute nonexistence of prior work.

## A. Citation-index coverage

At least three independent routes will be attempted and logged separately:

1. **Semantic Scholar API/site:** exact title, arXiv ID and paper/citations endpoint if a paper ID is resolved.
2. **OpenAlex API:** exact title and arXiv/RLJ identifiers; then `cites:<OpenAlex-ID>` or `cited_by_api_url` pagination.
3. **Google Scholar:** exact quoted title and `2406.11686`, recording any robot/challenge failure.
4. **DBLP/official RLJ/RLC page:** bibliographic identity/version cross-check and any exposed citation links.
5. **Crossref/OpenAIRE/other index fallback:** title/author query if a primary route fails or underindexes.

For every route record: date; URL/full query; matched anchor ID; reported count; title/authors/year/identifier of every returned citing work; failure or index gap. The deduplicated union merges arXiv/venue versions.

## B. Exact-identifier coverage

Run all of:

- exact full title in quotes;
- `2406.11686` and `arXiv:2406.11686`;
- `Golowich Moitra inherent Bellman error`;
- `Golowich Moitra offline reinforcement learning linear function approximation`;
- formal citation variants `Reinforcement Learning Journal 1 302 341`, `RLJ 2024 302--341`, and `RLC 2024 Paper38`;
- abbreviation variants `IBE offline RL`, `low IBE offline RL`, and `inherent Bellman error optimal policy`.

## C. Cross-formulation coverage

Two passes will combine the following families with `offline RL`, `optimal policy`, `coverage`, `misspecification`, `approximation error`, `upper bound`, `lower bound`, or `sample complexity`:

- inherent Bellman error / low IBE;
- approximate linear Bellman completeness;
- approximate Bellman closure;
- Bellman restricted closedness / policy completeness;
- misspecified linear function approximation;
- misspecified or agnostic offline RL;
- optimal-policy coverage;
- single-policy concentrability;
- optimal comparator / comparator policy;
- optimal-policy realizability;
- approximate dynamic programming;
- fitted value iteration under misspecification;
- linear versus square-root misspecification dependence;
- offline policy optimization under approximation error;
- coverage--misspecification interaction.

Every possible closing theorem must state whether its approximation parameter is a norm, squared norm, mean square, Bellman residual, total variation, or value error. A bound linear in a squared parameter is not an exponent improvement until definitions map.

## D. Venue, author, and backward coverage

- Search ICLR, NeurIPS, ICML, COLT, ALT, AISTATS, RLC and JMLR for 2024--2026.
- Inspect post-anchor publications/research lists of Noah Golowich and Ankur Moitra, including title changes, talks and extensions.
- Recheck anchor backward families: Munos; Munos--Szepesvári; Zanette low-IBE/actor--critic/restricted closedness; Uehara--Sun; Xie et al.; Foster et al.; Zhan et al.
- Search 2024--2026 follow-ups to those backward anchors.

## E. Saturation rule and terminal fallback

Search is defensibly saturated only if all five conditions hold:

1. Three independent citation routes successfully return results, or documented failures are compensated by independent API/venue/exact-identifier routes.
2. Every discovered forward citation is classified from its citation context; inaccessible full text remains explicit.
3. Two cross-formulation passes yield no new gap-critical theorem in the second pass.
4. No direct 2024--2026 result in the named major venues remains unclassified.
5. Every possible closing paper is inspected at theorem level.

If these conditions cannot be met because of access/index limits, the mandatory terminal label is `PARK-NOVELTY-UNRESOLVED / DO NOT PURSUE`; an active `HOLD` is forbidden. If saturation is reached, the final label must instead be `CLOSED-BY-PRIOR-WORK`, `OPEN-BUT-NOT-ICLR-SCALE`, or `SURVIVE-TO-IDEA-GENERATION` according to theorem equivalence and research value.
