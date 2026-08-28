# R5-R1-EXEC source and parent ledger

## 1. Ledger boundary

- Execution protocol SHA-256:
  `9A59FFF27D9980608B17A7CCE860DD1A7150D1DFA10F623EFB8CFF84705E730A`.
- Endpoint execution window: after protocol logging at
  `2026-08-13T16:39:39.9988119+08:00` and before ledger close at
  `2026-08-13T16:42:59.5274859+08:00`.
- The exact query for each endpoint is the deterministic `Di Vj Fk T`
  expansion frozen in the protocol.  No query string was shortened, retried,
  supplemented or replaced.
- Outcome label `EMPTY` means the configured search service returned no
  result for that endpoint.  It is not a source-absence, novelty, collision or
  theorem statement.

## 2. Complete 36-endpoint accounting

| Endpoint | Stratum | Venue | Semantic family | Result | Eligible primary locator |
|---|---|---|---|---|---:|
| `R5Q-001` | S1 | ICLR | explicit question | `EMPTY` | 0 |
| `R5Q-002` | S1 | ICLR | assumption boundary | `EMPTY` | 0 |
| `R5Q-003` | S1 | ICLR | tightness/transition | `EMPTY` | 0 |
| `R5Q-004` | S1 | ICML | explicit question | `EMPTY` | 0 |
| `R5Q-005` | S1 | ICML | assumption boundary | `EMPTY` | 0 |
| `R5Q-006` | S1 | ICML | tightness/transition | `EMPTY` | 0 |
| `R5Q-007` | S1 | NeurIPS | explicit question | `EMPTY` | 0 |
| `R5Q-008` | S1 | NeurIPS | assumption boundary | `EMPTY` | 0 |
| `R5Q-009` | S1 | NeurIPS | tightness/transition | `EMPTY` | 0 |
| `R5Q-010` | S1 | COLT | explicit question | `EMPTY` | 0 |
| `R5Q-011` | S1 | COLT | assumption boundary | `EMPTY` | 0 |
| `R5Q-012` | S1 | COLT | tightness/transition | `EMPTY` | 0 |
| `R5Q-013` | S2 | ICLR | explicit question | `EMPTY` | 0 |
| `R5Q-014` | S2 | ICLR | assumption boundary | `EMPTY` | 0 |
| `R5Q-015` | S2 | ICLR | tightness/transition | `EMPTY` | 0 |
| `R5Q-016` | S2 | ICML | explicit question | `EMPTY` | 0 |
| `R5Q-017` | S2 | ICML | assumption boundary | `EMPTY` | 0 |
| `R5Q-018` | S2 | ICML | tightness/transition | `EMPTY` | 0 |
| `R5Q-019` | S2 | NeurIPS | explicit question | `EMPTY` | 0 |
| `R5Q-020` | S2 | NeurIPS | assumption boundary | `EMPTY` | 0 |
| `R5Q-021` | S2 | NeurIPS | tightness/transition | `EMPTY` | 0 |
| `R5Q-022` | S2 | COLT | explicit question | `EMPTY` | 0 |
| `R5Q-023` | S2 | COLT | assumption boundary | `EMPTY` | 0 |
| `R5Q-024` | S2 | COLT | tightness/transition | `EMPTY` | 0 |
| `R5Q-025` | S3 | ICLR | explicit question | `EMPTY` | 0 |
| `R5Q-026` | S3 | ICLR | assumption boundary | `EMPTY` | 0 |
| `R5Q-027` | S3 | ICLR | tightness/transition | `EMPTY` | 0 |
| `R5Q-028` | S3 | ICML | explicit question | `EMPTY` | 0 |
| `R5Q-029` | S3 | ICML | assumption boundary | `EMPTY` | 0 |
| `R5Q-030` | S3 | ICML | tightness/transition | `EMPTY` | 0 |
| `R5Q-031` | S3 | NeurIPS | explicit question | `EMPTY` | 0 |
| `R5Q-032` | S3 | NeurIPS | assumption boundary | `EMPTY` | 0 |
| `R5Q-033` | S3 | NeurIPS | tightness/transition | `EMPTY` | 0 |
| `R5Q-034` | S3 | COLT | explicit question | `EMPTY` | 0 |
| `R5Q-035` | S3 | COLT | assumption boundary | `EMPTY` | 0 |
| `R5Q-036` | S3 | COLT | tightness/transition | `EMPTY` | 0 |

### Totals

| Accounting unit | Executed | Nonempty | Empty |
|---|---:|---:|---:|
| S1 | 12 | 0 | 12 |
| S2 | 12 | 0 | 12 |
| S3 | 12 | 0 | 12 |
| ICLR | 9 | 0 | 9 |
| ICML | 9 | 0 | 9 |
| NeurIPS | 9 | 0 | 9 |
| COLT | 9 | 0 | 9 |
| Explicit-question family | 12 | 0 | 12 |
| Assumption-boundary family | 12 | 0 | 12 |
| Tightness/transition family | 12 | 0 | 12 |
| **Total** | **36** | **0** | **36** |

No endpoint was added after observing an empty result.  The likely operational
concern—that the conjunction of six quoted domain phrases, a venue clause and
an open-question clause is too restrictive—cannot be repaired inside the
immutable phase and supplies no scientific evidence.

## 3. Full-text and reference-verification accounting

| Budget | Used | Successful full texts | Failed retrievals | Unused |
|---|---:|---:|---:|---:|
| Discovery primary full texts | 0/18 | 0 | 0 | 18 |
| Lineage/collision reserve | 0/12 | 0 | 0 | 12 |
| Optional post-selection collision reserve | 0/4 | 0 | 0 | 4 (subset of unused reserve) |

Because no endpoint returned a primary locator, no primary PDF/HTML full text
was retrieved or hashed and no quote was admitted.  The required reference-
verification workflow therefore has an empty input set: Crossref/title/author/
year/venue/DOI field comparisons executed for `0` records.  No bibliographic
entry is added, removed or corrected.

## 4. Source leads

| Lead ID | Stratum | Quote (<=25 words) | Page/section | Full-text locator/hash | Disposition |
|---|---|---|---|---|---|
| `R5R1-L01`--`R5R1-L06` | — | — | — | — | `VOID — NO RETURNED PRIMARY LOCATOR; NO FILL RIGHT` |

Lead count is `0/6`; each stratum contributes `0/2`.  Search snippets are not
used as sources.  There are no source theorem, source access, assumption,
quantifier, backward theorem or forward theorem fields to populate.  This is
an intake non-admission, not a kill of any external problem.

## 5. Parent packets, fatal gates and shortlist

No lead satisfies the prerequisite “author-explicit question in a retrieved
primary full text.”  Therefore no parent packet may legally be created and no
scientific parent fatal gate is evaluated.

| Parent ID | Source lead | Parent packet | R1-PF | Disposition |
|---|---|---|---|---|
| `R5R1-P01`--`R5R1-P03` | none | not created | not applicable | `VOID — NO SOURCE-EXACT INPUT` |

- Parent count: `0/3`.
- Shortlist count: `0/3`.
- R1-PF positive/negative outcome envelopes: `0`, because no parent exists.
- Direct/standard collision conclusions: `0`; a search non-hit is not a
  collision clearance.
- Domain exhaustion claims: `0`.

## 6. Hostile source-level Reviewer-2 audit

**Strongest objection:** all 36 endpoints returning empty is more consistent
with an overconstrained query grammar or search-service parsing limitation than
with a scientifically sparse frontier.  A process that freezes long exact
phrases can have perfect compliance and zero recall.

**Verdict:** sustained as a process limitation, but not repairable in this
phase.  Query simplification, synonym replacement, direct-title lookup or an
additional endpoint would violate the result-blind seal.  The only honest
allocation action is to return an empty source set and null, without treating
the outcome as literature, novelty or domain evidence.
