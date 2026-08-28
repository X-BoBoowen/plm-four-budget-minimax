# Frozen Formulation Forks

Fork set frozen at: 2026-08-11T20:14:49.2694710+08:00  
Rule: exactly F-A/F-B/F-C were compared; no post-result fourth fork is allowed.

## F-A — squared soft balance

Object:

`L_S^sq(g)=E||E[g|S]-u||^2`.

Source mapping: exactly twice Euclidean phi-balancing minus a simplex constant, evaluated per scope cell. Smooth in soft router outputs. The R5 scalar kernel is an exact member under a two-expert affine gate.

Expected bridge: conditional-mean projection identity plus one finite-domain task-versus-scope operator theorem.

Counterexample gate: distinguish the exact collapse threshold from any stronger claim that the same generalized eigenvalues determine the whole interior/full phase diagram.

## F-B — native hard-soft bilinear LBL

Object:

`L_S^bil(h,p)=E_S <E[h|S],E[p|S]>`.

Source mapping: exact for Switch/GShard/Qiu up to published scale factors. Its scope difference is a conditional cross-covariance. It can be negative even with top-1 dispatch consistent with every token's soft probability: take two equally likely scopes and two experts. In scope A, three of four tokens have `p_1=51/100` and one has `p_1=1/100`; in scope B, one has `p_1=99/100` and three have `p_1=49/100`. Then

- `f_1(A)=3/4`, `P_1(A)=77/200`;
- `f_1(B)=1/4`, `P_1(B)=123/200`;
- global `f_1=P_1=1/2`;
- the unnormalized two-expert scope-minus-global inner product is `-23/400`.

Thus scope refinement is not a variance monotonicity statement. Because `h=top1(p)` is discontinuous and the old scalar kernel uses a smooth square rather than the exact hard-soft product, selecting F-B would add a non-smooth routing/training bridge and would fail exact scalar compatibility.

## F-C — local generalized curvature

Object: at a symmetric router/expert point, eliminate expert perturbations and form

`H_eff=H_rr-H_re H_ee^dagger H_er`,

then compare `H_eff+lambda V_S` on the simplex tangent space.

This is an analytic method, not by itself a native balancing objective. Pseudoinverse use is legal only after separating expert gauge/null modes and proving the relevant range conditions. A purely local generalized-eigenvalue stability criterion is routine and below the frozen paper floor. F-C may audit the second-order consequence of F-A but cannot be mixed in as a second controlling formulation.

## Fatal comparison

| Criterion | F-A | F-B | F-C |
|---|---|---|---|
| Source nativeness | exact Euclidean phi reduction | exact classic LBL | not an objective |
| Exactness | exact population functional | exact, scale retained | exact only after model/Hessian specified |
| Differentiability | smooth soft gate | hard dispatch discontinuity | model-dependent |
| Observable quantities | router probabilities and declared scope | hard dispatch + probabilities | Hessian blocks/optimizer point |
| Hidden-label risk | none | none | none if carefully defined |
| Scalar kernel compatibility | exact | false without changing objective | method recovers local scalar Hessian only |
| Finite-domain extension | direct | would need nonsmooth bridge | direct but merely local by default |
| Strongest natural conclusion | exact structural identity and possible global collapse theorem | cross-covariance; sign not fixed | local stability threshold |
| Bridge count | two | at least three | only one, but theorem too routine |
| Collision risk | high at B1; lower if global resolvent theorem survives | high with classic LBL literature | very high textbook risk |
| ICLR floor | possible only with global finite-domain structure | not in F0 scope | fails alone |

## Pre-derivation disposition

- F-A: `SELECTABLE`, subject to exact global theorem and collision gates.
- F-B: `REJECT AS CONTROLLING FORMULATION` because exact R5-kernel compatibility and smooth two-bridge closure fail.
- F-C: `REJECT AS CONTROLLING FORMULATION`; retain only as an audit lens inside F-A.
