# JDP-B1-FORMULATION-A0 Preliminary Collision Matrix

Status: `BASELINE THEOREM-LEVEL COMPARISON COMPLETE — FATAL COLLISION GATE NOT REACHED`

## 1. Exact-field comparison

| Work | Context quantifier | Private record/output | Scale/reward interface | Closest conclusion | FU relation | FL relation |
|---|---|---|---|---|---|---|
| Azize--Basu 2024 | “arbitrary/adversarial”; formal fixed sequence | `(A_t,r_t)`; future actions only | Conditional 1-sub-Gaussian noise; norms and sensitivity unstated | Reports upper/lower gap | Parent, but cannot type FU's finite display | Parent, but cannot type FL's finite display |
| Shariff--Sheffet 2018 | Arbitrary decision sets | Context/reward; future actions only | `L,B,S` bounds and bounded realized joint row | Adversarial upper with `T`-growing correction | Same direction, wrong target rate plus added source assumptions | No adversarial contextual lower; fixed-set MAB lower is a different family |
| He--Zhang--Zhang 2022 | Contexts i.i.d. over time | Future actions in privacy clause | Sub-Gaussian distribution class; unit parameter ball in private application | `Omega(sqrt(dT log K)+d/(epsilon+delta))` | Compatible lower endpoint | Does not provide deterministic nonstationary transcript lower or exact embedding |
| Chen et al. v2 | `x_t iid~P` | Bounded `(x_t,r_t)`; `a_{-t}` | Bounded features/rewards | Thm. 6.2: `sqrt(T)` nonprivate part plus `T`-independent privacy part | Exact horizon exponent but wrong context/output/model quantifiers | Excludes an iid FL hard family; does not cover deterministic distribution shift |
| Sarmasarkar 2026v2 | No assumption on adversarial sets in M2 | Bounded GLM user records; `a_{-t}` | `||x||<=1`, bounded reward, bounded parameter | Thm. J.8: adversarial upper with growing privacy correction | Exact context direction, wrong target exponent/output/reward interface | Upper endpoint suggests a possible exponent; no necessity theorem |
| FLIPHAT 2025 | Stochastic sparse high-dimensional model | JDP under its own record convention | Sparsity plus anti-concentration/margin-type structure | Near-optimal sparse-regime regret | Assumption- and model-restricted, not FU | Cannot support dense adversarial growing lower |

## 2. FU collision verdict

No mandatory theorem is a direct corollary-level collision with conditional FU:

- Chen has the target horizon exponent but not arbitrary exogenous contexts;
- Sarmasarkar has arbitrary contexts but not the target exponent;
- Shariff has official future-only JDP but not the target rate and requires a
  bounded record.

These works also do not compose automatically. Chen's information-weighted
regression uses i.i.d. data, whereas Sarmasarkar's confidence/switching proof
is tied to its own private releases and error scales. Replacing one subroutine
does not yield a published-exact edge.

Because FU already fails exact source typing, fatal Gate 6 is `NOT REACHED`.
“No direct collision in five baseline texts” receives zero novelty credit.

## 3. FL collision verdict

No mandatory theorem proves the conditional nonstationary future-transcript
contraction. He Prop. 4.3 is not an exact ancestor for the deterministic
two-block code; Chen is a positive stochastic theorem that functions as a
boundary falsifier; Sarmasarkar supplies only an upper endpoint.

The closest danger is not a direct lower-theorem collision but a positive
private phased algorithm that would falsify `L_L` on its finite code family.
That possibility remains open and is not converted into evidence by a search
non-hit.

Because FL already fails exact source typing, fatal Gate 6 is `NOT REACHED`.

## 4. Definition collision

There is a direct **definition-level**, not theorem-level, collision in the
claimed baseline:

- official Azize Def. 2 and ancestor Shariff Def. 1: `E_{>t}`;
- Chen Def. 7 and Sarmasarkar Def. C.4: `a_{-t}`.

The frozen protocol adopted the second while naming the first as the official
source. This cannot be repaired by calling the modern definition “widely
adopted”; it changes the learner class. Together with the missing scale, this
triggers source-typing Terminal C.

## 5. Preliminary collision conclusion

`NO NOVELTY DETERMINATION`. Neither conditional target has a direct theorem
collision in the audited baseline, but neither is a legal source-exact
formulation. Collision non-hit cannot override fatal Gate 1.
