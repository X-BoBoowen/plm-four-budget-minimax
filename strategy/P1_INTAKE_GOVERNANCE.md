# P1 Future Successor Intake Governance

**Authority status:** `ADOPTED — GOVERNANCE ONLY`  
**Adoption time:** `2026-08-09T23:22:39.2054813+08:00`  
**PI decision:** `ADOPT P1 DESIGN AS FUTURE SUCCESSOR INTAKE GOVERNANCE UNDER S3-P2 — NO PHASE OR RESEARCH AUTHORIZED`

This file faithfully records the adoption of the already frozen P1 design. It does not redesign P1, create or name a future phase, execute intake, authorize research, amend S3-P2, modify Phase 1R8, or revive any historical object.

## 1. Authority hierarchy

The governing order is:

1. `strategy/FINAL_STRATEGY.md` together with `strategy/S3_P2_AMENDMENT.md`;
2. this P1 adoption record;
3. the frozen components under `strategy/p1_design/`;
4. any future concrete phase protocol separately approved by the Research PI.

If P1 and S3-P2 conflict, S3-P2 controls and the future phase is blocked. S3-P2 must not be modified to preserve a P1 implementation.

P1 is not a new research-strategy name, does not replace S3-P2, does not modify Phase 1R8, does not revive any historical object, and governs only a future `parent -> descriptor -> selected child -> eligibility` intake layer.

## 2. Pre-adoption integrity record

- PI adoption attachment SHA-256:
  `2837CF2A5EA8912232409A5208BF4331431FA9C1967680EE3529519BCC93403A`.
- Expected/current frozen design-protocol SHA-256:
  `A6C85C4CD8D7A72CFC5F3B7B0117A5A722B45B997B1B3DBFC3AD982E96ED1A24`.
- `strategy/FINAL_STRATEGY.md` SHA-256:
  `795F86E82EF4A73811242C360232D2B0107134635DBB8D410E8D5CE946AF3A5C`.
- `strategy/S3_P2_AMENDMENT.md` SHA-256:
  `4714CEF1D3DDCBBD4369C4FD5D7A3087F14709B7E65E6BA7568178DBE8722CEF`.
- Pre-adoption `DECISION_LOG.md` SHA-256:
  `2F0F83D5B2C750D4A43C5152176D5C296FC89A7A724517684B76D55EC81E8F48`.
- Pre-adoption `PROJECT_STATE.md` SHA-256:
  `E3EDAEBB577072BBC91FFDCE1B7C0DF3ADF4DB6762178F72A831A6025546BD89`.
- Unexplained mismatches: `0`.

## 3. Frozen design-file manifest

| Frozen component | SHA-256 |
|---|---|
| `strategy/p1_design/DESIGN_PROTOCOL.md` | `A6C85C4CD8D7A72CFC5F3B7B0117A5A722B45B997B1B3DBFC3AD982E96ED1A24` |
| `strategy/p1_design/ARCHITECTURE_CANDIDATES.md` | `F1AAD52F5BF04423BD4543FF189D3F68F72E6F8AC1C36326BA37B5FC91F449CF` |
| `strategy/p1_design/NORMATIVE_CAP_SEMANTICS.md` | `84E12DB8244FD664EB032F434D2186EA957EE53D27F087F2CDF5C8688AA0D380` |
| `strategy/p1_design/OBJECT_EXACTNESS_SPEC.md` | `5C6DA9B30F701EE2C2FF9488C937EC3FCC184D028D36FC20CEB868727CF03648` |
| `strategy/p1_design/UNCERTAINTY_DESCRIPTOR_SCHEMA.md` | `2B5615702E5D9C8F51B417B3EAD88DE4CDF144350396ACA70B997366342D45A6` |
| `strategy/p1_design/SLATE_GENERATION_SPEC.md` | `486BE70A98D5813926F0AF6CE49A5CDB9474867136E220DE430321A2D5B35E0E` |
| `strategy/p1_design/SELECTION_PROTOCOL.md` | `6C814AAB60E7342E6CDD73203835D7CE2AD35BF1C4440011D61BC1ABB62C8910` |
| `strategy/p1_design/LINEAGE_AND_TOMBSTONE_SPEC.md` | `22F2A9CEC66B63174A352A567B9A11AA97674AB028377D3D42321A018F1DB689` |
| `strategy/p1_design/BUDGET_AND_STOP_RULES.md` | `BA59F40130E570EE03469BF6EBD1A4BE3B8EF595456AA63C15BB64ABBC65B498` |
| `strategy/p1_design/TIME_CENSORED_BACKTEST.md` | `6D88B2B1389D4ADD88D4C6292AF2E17830F2D5CA02BC2C042359824C079BFBD3` |
| `strategy/p1_design/FINAL_DESIGN_RECOMMENDATION.md` | `A1347F7D3B51F0167125C2AA87B9A98AD3839A22EC229318AEA34312A15DC466` |

The associated design red-team file is `review/P1_DESIGN_RED_TEAM.md`, SHA-256
`261F49DEE1B1F3B7C777CC12776F0DA89CC811BD2751650BC9804B47456682E9`.

### Canonical P1 design-tree hash

The canonical tree contains the 11 files under `strategy/p1_design/`. For each file, form `relative/path=FILE_SHA256` using forward slashes; sort rows ordinally; join them with UTF-8 newline bytes and no final newline; then take SHA-256.

**Canonical tree SHA-256:**
`B4D01A7DAB8F4BF27EFA46A2CCF54D2D31E324C7A65407E2864F4535C60ED83B`.

Any unexplained future mismatch against the manifest or tree blocks the future phase. It does not authorize reconstruction, repair, or redesign.

## 4. Adopted architecture and slate cap

The adopted architecture is C:

> `SIMULTANEOUS SLATE WITH S3-P2 BOUNDED-INCONCLUSIVE SEMANTICS`

For each future frozen parent, `K=3` is an at-most hard cap, never a quota. Zero, one, two, or three descriptors are legal. Slots cannot be filled after a stop, transferred across parents, regenerated after a verdict, or increased. Unused preallocated IDs permanently have no fill right.

## 5. Exactness hierarchy

The future Object/descriptor chain must make explicit every type, domain, codomain, native access, unavailable information, target, interaction order, quantifier order, and dimension role.

- A dimension may be an explicitly declared scalable symbol.
- `scalable` is not `unspecified`.
- A typing dimension that is neither fixed nor declared scalable is a fatal failure.
- A local restriction must be prospective and must not silently replace the parent claim.
- A rational, finite, fixed-size, or representative restriction cannot be treated as exhaustive without a frozen supporting reduction.
- The Object layer is not required to contain a complete theorem or probe certificate.

## 6. Bounded-inconclusive semantics

Route and falsifier caps govern one bounded research investment; they do not automatically exhaust the complete scientific proposition.

- Search, solver, proof, or timeout non-hit is not mathematical evidence.
- A route-specific, construction-family, legality, centrality, or local-constraint failure does not automatically make the complete proposition false.
- A positive signal supports only the exact frozen local certificate and no later bar automatically.
- Without a signal or certified failure, the legal terminal result is
  `INCONCLUSIVE — CLOSE/PARK WITHOUT CREDIT`.
- A global nonexistence certificate is required only when the output asserts nonexistence over the complete frozen domain, or when a frozen finite exhaustive reduction makes the local decision complete.
- A global two-sided theorem-complete precondition is forbidden.

Logical truth, the frozen local claim, the route cap, the falsifier cap, a positive signal certificate, a route/falsifier-specific failure certificate, inconclusive, and a global nonexistence certificate remain distinct layers.

## 7. Descriptor and batch-freeze invariants

Each uncertainty descriptor has exactly the adopted 24 fields. Descriptor IDs, common generation instructions, caps, prohibited content, distinctness rules, and stop rules are frozen before content generation.

Descriptors must differ materially in all three axes:

1. dependency position;
2. mechanism; and
3. decision effect.

All actual descriptor bytes and the batch manifest are frozen and hashed before any fatal-screen or selector verdict. Generation cannot observe selector output. No post-seal edit, synonym fill, assumption tweak, result-responsive alternative, or fourth descriptor is legal.

## 8. Selection invariants

Layer 1 applies only the frozen structural fatal gates, including inheritance, native access, type/domain/codomain/dimension, quantifiers, strict-subproblem status, circularity, obvious standardness, bypass, hidden oracle, theorem drift, and same-mechanism/cap-scope integrity.

Full novelty, G7/G8/G9, paper floor, contribution stack, proof promise, and post-signal lift do not enter the pre-signal selector.

Layer 2 uses only the frozen lexicographic order:

1. central decision value;
2. truth plus false/inconclusive allocation value within the same mechanism;
3. nonstandard evidence;
4. source-native falsifier quality;
5. bounded investment;
6. assumption realism;
7. quantifier clarity; and
8. soft risk burden.

Numerical averaging and proof convenience, expected positivity, fashion, prestige, novelty feeling, paper story, survivor scarcity, coverage, or sunk cost are forbidden. If there is no unique eligible maximum, the result is zero.

## 9. Tombstone and no-replacement invariants

At most one descriptor becomes one selected child, and that child receives at most one eligibility audit. If the selected child or eligibility audit fails, replacement count is exactly zero. A runner-up cannot be promoted and selection cannot be rerun.

Every nonselected descriptor remains byte-preserved with:

> `NOT SELECTED — ZERO CREDIT — NO SAME-PARENT REUSE IN THIS PHASE`

Nonselection is not theorem falsity and creates no automatic future reuse right. Any material change closes the lineage. Backtracking, replacement, or synonym revival is a protocol breach.

## 10. Future approvals still required

This adoption approves none of the following:

1. future phase identity;
2. historical-exclusion snapshot;
3. domain selection;
4. query families or source budget;
5. literature search;
6. Object generation;
7. descriptor generation;
8. child selection;
9. eligibility audit;
10. probe design or execution; or
11. theorem, proof, experiment, or paper work.

P1 adoption does not automatically name or authorize `Phase 1R9`. The next PI decision may only concern whether to authorize definition of a new future intake phase identity.

## 11. Scientific-state preservation

The adoption produces governance authority and zero scientific credit.

- Phase 1R8 remains closed with zero portfolio and zero scientific credit.
- R8-O06/U06/E06 remain unchanged.
- R4-O01, R6-P01, G01/G02, Round 7, and every historical kill/park/collision/no-credit state remain unchanged.
- Active Object: `0`.
- Active descriptor: `0`.
- Active uncertainty: `0`.
- Active eligibility candidate: `0`.
- Active probe/theorem/proof/experiment/Idea/Program/paper: `0`.

## 12. Amendment and conflict rule

The frozen files under `strategy/p1_design/` cannot be overwritten or silently repaired. A clerical correction to this adoption record must be append-only, identify before/after hashes and time, and change no authority, invariant, scientific state, or scope. Any material change requires explicit new PI design authority and cannot inherit adoption credit. Any S3-P2 conflict blocks the future phase rather than amending S3-P2.

## 13. Single terminal adoption state

`P1 DESIGN ADOPTED AS FUTURE SUCCESSOR INTAKE GOVERNANCE — NO PHASE OR RESEARCH AUTHORIZED`
