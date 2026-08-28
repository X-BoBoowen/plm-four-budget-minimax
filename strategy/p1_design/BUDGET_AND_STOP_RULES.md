# P1 Budget and Stop Rules

## Fixed ceilings per frozen parent

| Resource | Hard cap | Transfer/replacement |
|---|---:|---|
| Reserved descriptor IDs | 3 | No transfer; unused IDs remain unused |
| Actual descriptor files | At most 3 | No fill after generation stop or batch seal |
| Fields per descriptor | Exactly 24 | No appendix or extra scientific field |
| Descriptor file length | At most 2,000 words | No transfer among descriptors |
| Descriptor-generation time | At most 20 minutes per reserved ID and 60 minutes total per parent | Earlier unused time cannot extend a later ID or another parent |
| Frozen source loci used per descriptor | At most 4 pinpoint loci already present in the parent/source record | No new search; no full lineage audit |
| Fatal-screen artifact | 1 register row per descriptor, at most 400 words | No repair memo |
| Selection artifact | 1 register per parent, at most 1,500 words | No added criteria/evidence |
| Selected children | At most 1 | Replacement count = 0 |
| Eligibility audits | At most 1 for the selected child | No type shopping or second probe type |
| Material amendments | 0 after generation observation | Clerical append-only repair only |

Wall-clock caps are prospective governance ceilings, not evidence. A timeout yields a generation stop or later inconclusive state; it never establishes mathematical failure.

## Evidence-depth boundary

Descriptor generation and selection may use only:

- the frozen parent Object and its exact parent hash;
- the parent phase's already frozen source ledger and pinpoint theorem loci;
- the authoritative S3-P2 strategy/templates;
- the future frozen historical-exclusion snapshot.

They may not perform a new literature query, retrieve additional full text, conduct a vertical theorem-lineage audit, infer novelty from search absence, or expand a source family. Full collision and lineage auditing remains a post-signal gate under S3-P2.

## Prohibited work inside P1 intake

No descriptor, selection, child-envelope, or eligibility-precheck budget may be spent on:

- a proof or proof sketch;
- a witness/counterexample construction;
- enumeration, grid search, solver, symbolic search, or simulation;
- a full theorem formulation or main contribution stack;
- full literature lineage or novelty audit;
- experiment or paper text;
- generating an alternative after seeing any screen, selection, child, or eligibility result.

## Mandatory stop rules

Stop immediately for the parent on the first applicable condition:

1. parent Object fails exactness or an inherited early hard gate;
2. no genuinely distinct descriptor can be generated under the charter;
3. descriptor generation reaches its time/file/word/source cap;
4. batch seal is invalid or any descriptor changes after seal;
5. all descriptors fail Layer 1;
6. Layer 2 has no unique maximum;
7. selected child requires material change;
8. selected child fails the one eligibility audit or has `NO LEGAL PROBE TYPE`;
9. an unauthorized search, proof, witness, solver, enumeration, amendment, extra route, or hidden oracle is proposed;
10. any no-replacement or tombstone invariant is violated.

The terminal is the narrow recorded failure or `PARK/CLOSE WITHOUT CREDIT`, never replacement.

## Zero and no-slot-transfer rules

K is a ceiling. The process must accept zero at generation, screen, selection, child, or eligibility. A zero outcome cannot relax exactness, distinctness, standardness, centrality, cap, or selection rules. Capacity cannot move between descriptors, parents, domains, phases, routes, or falsifiers. Portfolio wipeout cannot increase K, reopen an unused ID, create a fourth descriptor, or promote a tombstoned runner-up.
