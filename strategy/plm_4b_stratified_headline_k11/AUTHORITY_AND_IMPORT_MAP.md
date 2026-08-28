# Frozen Authority and Import Map

**Freeze time:** `2026-08-23T22:52:09.2811594+08:00`

## Authoritative model and minimax interface

- Q1: `strategy/plm_4b_q1_proof_closure_r1/Q1_MODEL_AND_QUANTIFIERS.md`, SHA-256 `2FEDC7BB08751977864F8F2FBFF97CDA998DE8F3D0E2007BDABDFBF95EB35B12`.
- M1: `theory/plm_4b_program/FORMAL_MODEL_M1.md`, SHA-256 `28D8DC77C09A08330E8DE3A6209F46B1B8EA6C97D8E78277036C34E4B6D55AD1`.
- Risk object: the same scalar pair-indexed minimax number `R_{n,rho}^{pair}(a,s,b,t)` with order `sup_Gamma inf_{Borel delta_Gamma} sup_{P in law(Gamma)}`; the public pair is known before estimator selection; risk is expected absolute error; the data contain `N=2n` independent tuples.

## Authorized imports

| Role | Authority | Imported fact | Import is not allowed to expand into |
|---|---|---|---|
| Interior upper | K3-R1 final/theorem `36D579...49477` / `279640...8D44C` | fixed-pair Borel public selector with fallback/clipping and `C_rho(q+X)` risk for every `n` and budget | a common untagged estimator, budget adaptation, efficient computation, or a boundary theorem |
| Scope/boundary | K5 final/slack `55E021...55DBB` / `F6A537...80362`, K5 saturation files | E emptiness; strict-interior feasibility; saturation identification and parametric rate | continuity of constants across the boundary or a claim about all PLM models |
| Native q and P | K6 final/native-q `86AFC9...CD218` / `85BB87...C25D0` and K6 proof artifacts | `R>=c_{q,rho}q` and `R>=c_{P,rho}P`, all `n`/budgets | addition of Bayes risks or transfer to another loss/model |
| O | K7 final `A654D4...F9368` and K7 proof artifacts | `R>=c_{O,rho}O`, all `n`/budgets | symmetry with P beyond what is proved |
| Algebra only | K8 final `6606DD...C1489` and result/minimal obligations | `S0:=ab+M+O+P <= X <= 2S0`; source proof transfer is unavailable | use of source `q+AB+M` as a project lower proof |
| ab | K9 protocol/result/proof `E91DC7...62B0` / `A3A090...9477` / `E17C6C...339` | `R>=c_{ab,rho}ab`, all `n`/budgets | standalone novelty or a new testing method |
| M | K10 protocol/result/proof `2DF66F...5E65` / `18CC5C...D6E` / `DE8962...B8D6` | `R>=c_{M,rho}M`, all `n`/budgets | novelty of the squared-minimum phenomenon |

All abbreviated hashes above are labels only; the complete verified hashes are recorded in `DECISION_LOG.md` and must be used for acceptance checks.

## Protected paper authorities

- Candidate-C0 TeX/PDF: `40406980C3D0480C31658D8FBBCA3FA3BF69C287840582B5969439E64F399388` / `CB05F630FA87FDC57DE31DE886AECB4D5C1A9EAF0A797D300C2608A374C5367D`.
- Technical master/master-R1: `4BF2A72EEC6DC775C4CF9E912D9998A6EB69141906327804E078A50A64F1E714` / `4AEC180BCB17A32DEB80F27241374D179FF2AD326116C2A81E08F9221208E483`.
- Lower appendix: `B242B73D66E2B6DEB72DA5732E84DBC488D20D7AAB360523009D487F25CBDE10`.
- Canonical bibliography copies: `B2E428B79BC5E8C6F2984BFE747E7583DE0DDAA787A3C3C7B865097DF8CC0B37`.

## Compatibility gate

An import fails if its statistical model, public information, minimax order, loss, sample-size convention, budget range or fixed-`rho` constant dependence differs materially from Q1/M1. Similar notation is not evidence of compatibility.
