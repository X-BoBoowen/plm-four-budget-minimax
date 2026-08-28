# Phase 2R7 Quantifier Audit

This S1 audit fixes the propositions that later branches are allowed to address. It does not formulate a theorem branch.

## 1. R7-G01 quantifier string

Let `Mem^0_H(n)` denote the infimum worst-case auxiliary length over source-valid central `(0,0)` schemes for realizability testing. This notation is bookkeeping only; it is **not** an admissible structural characterization parameter.

The frozen scheme quantifiers are:

`exists (possibly randomized) Learn,Unlearn` such that  
`for every n, every D in Z^{<=n}, every deletion index set I, every W' subseteq {YES,NO}`,

`Pr[Unlearn(D_I,aux(D)) in W'] = Pr[Learn(D\D_I)_solution in W']`,

with `|aux(D)| <= s_H(n)` for every `D` and no ticket/remainder access.

### G01 audit findings

1. **Exact is distributional.** `(0,0)` means equality to the retraining output law. It does not quantify “there exists a correct unlearning output” and does not force deterministic algorithms.
2. **Worst-case memory.** A hard distribution can prove a lower bound, but the target is not expected auxiliary length.
3. **Deleted data are observed.** A lower bound that hides `D_I` from `Unlearn` attacks a stronger restriction and is not native evidence.
4. **Arbitrary deletion is simultaneous-query correctness.** The same retained state must answer every deletion subset. It is not an online sequence of state-updating deletions unless a branch proves equivalence.
5. **Theorem 4.3 does not give sufficiency.** Finite eluder dimension is a necessary proxy through a lower bound, not a characterization.
6. **D.3 has extra structure.** The version-space-compression consequence is evaluated at `e(H)+2m(H)+1`; removing `m(H)` changes the claim.
7. **Open Problem 1 is parameter-unspecified.** Exact upper results may be described as strong answers, not as verbatim restatements of an explicitly exact open problem.
8. **ERM is not automatic.** Appendix G transfers lower-bound instances and gives ticketed realizable-data constructions; a central upper requires a new audit.

## 2. R7-G02 proposition separation

### Uniform-VC

`exists universal constants c>0, C<infinity and a fixed polynomial p` such that  
`for every d>=1 and every represented class F with VC(F)<=d, there exists a declared-access learner A_F` such that  
`for every horizon T, every mu, every f* in F, and every legal adaptive adversary`,

`E[MisErr_T+AbsErr_T] <= C p(d,log T) T^{1-c}`.

The exponent `c` and polynomial form are universal; the algorithm may depend on the declared class representation but not on `mu,f*`, or corruption indicators.

### Pointwise-Class

`for every fixed represented F with finite VC, there exists a learner A_F and a sublinear function r_F(T)=o(T)` such that  
`sup_{mu,f*,adaptive adversary} E[MisErr_T+AbsErr_T] <= r_F(T)`.

Constants and rate may depend on `F`. This is strictly weaker than Uniform-VC.

### Characterization

There is a source-native structural quantity/condition `Q(F)` defined without minimax error or target behavior, and explicit functions converting `Q` to a rate, such that:

- finite/controlled `Q(F)` implies a full-feedback adaptive unknown-marginal learner with sublinear expected combined error; and
- failure/divergence of `Q(F)` yields a native lower-bound obstruction.

The relation to reduction dimension, inference dimension, certificate dimension, and resilient scores must be proved in both directions or separated by examples.

## 3. Class-sequence and diagonalization audit

| Evidence object | What it can establish | What it cannot establish without more work |
|---|---|---|
| One fixed finite-VC class with `Omega(T)` for infinitely/all large `T` | Kills Pointwise-Class and therefore Uniform-VC. | Nothing further. |
| For every universal `c>0`, a fixed class `F_c` of bounded/controlled VC with `Omega(T^{1-c/2})` for all large `T`, with lower constants controlled against the proposed polynomial | Can refute a claimed universal exponent after exact quantifier comparison. | Does not show any fixed class is non-sublinear. |
| A class `F_T` chosen separately for each horizon | At most a finite-horizon minimax lower bound over a class family; may attack a fully uniform finite-horizon theorem if `d` and constants are controlled. | Does not refute Pointwise-Class. It may fail to refute Uniform-VC if `d(F_T)` or hidden constants scale with `T`. |
| An oblivious hard tree | Valid lower evidence because oblivious adversaries are a subset of legal adaptive adversaries, provided the unknown-marginal protocol and costs match. | Does not by itself demonstrate an adaptivity-specific obstruction or explain the adaptive/oblivious gap. |
| A compiled disjoint-union class | Can establish a fixed-class theorem only if the construction preserves finite VC, uses one fixed domain/class/marginal protocol for all horizons, and prevents cross-component information leakage. | A mere union over `T` usually has infinite VC or lets the learner infer the active component. |

### Mandatory single-class compilation obligations

Any G02-L claim of pointwise linear hardness must specify and later prove:

1. one fixed domain and one fixed class independent of `T`;
2. finite VC after compilation;
3. a single fixed marginal for each lower-bound instance, chosen before play;
4. legal adaptive timing with no current-round reaction;
5. no corruption-indicator leakage through component tags;
6. a lower bound for every learner under expected combined error;
7. linear scaling for arbitrarily large horizons, not one horizon per component.

## 4. Expectation and feedback audit

- Expected combined error is the frozen target. An expectation bound is not called high probability.
- A deterministic/pathwise mistake bound plus an expected abstention bound implies an expected combined bound, but not a tail bound.
- The censored model is a separate source theorem and is excluded from all branches in this round.
- Computational access is not hidden in the existential learner quantifier. Any Program must state whether it is information-theoretic, oracle-based, or efficient under an explicit representation.

## 5. S1 disposition

- `R7-G01: SOURCE/QUANTIFIER COHERENT AFTER UNIQUE REPAIR`.
- `R7-G02: SOURCE/QUANTIFIER COHERENT`.

Both may enter S2. No branch has yet been generated.

