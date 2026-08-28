# Proposed theorem-field delta (not implemented)

Controlling repairs: X1 (fixed infinite standard Borel covariate space) and
R1 (sequential pointwise representation).  Q1, expected \(L_1\) loss, the
rate formula, constant-variance model, known budgets, and pair-specific rule
remain invariant.

## Exact candidate model text

### Covariate-space sentence

Replace the opening field by:

> Fix once and for all a nonempty infinite standard Borel measurable space
> \((\mathcal X,\mathcal A)\).  All laws, public class pairs, decision rules,
> and hard families below are defined on this same space.  The covariate law
> \(P_X\) may depend on the public instance, sample size, and declared budget
> cell where the Q1 quantifiers permit, but the ambient measurable space may
> not change.

### M1 representation sentence

Replace “countable pointwise-dense measurable representations” by:

> For each public class \(\mathcal G\), the learner receives an ordered
> countable measurable representation
> \(\mathcal G^{\rm rep}=\{g_j:j\in\mathbb N\}\subset\mathcal G\), obeying
> the same pointwise envelope and measurable evaluation interface, such that
> for every \(g\in\mathcal G\) there exists a sequence
> \(g_{j_k}\in\mathcal G^{\rm rep}\) with
> \(g_{j_k}(x)\to g(x)\) for every \(x\in\mathcal X\).

State immediately that this assumption, plus the fixed envelope, makes the
represented and full-class population \(L_2(P_X)\) approximation infima and
all finite-sample continuous objectives equal.

### Q1 risk

Retain exactly

\[
 \sup_{\Gamma\in\Gamma_{\rho,n}(a,s,b,t)}
 \inf_{\delta_\Gamma\ \mathrm{Borel}}
 \sup_{P\in\mathcal P(\Gamma)}
 \mathbb E_P|\delta_\Gamma-\beta(P)|.
\]

Here every \(\Gamma\) is a class pair on the already fixed infinite
\(\mathcal X\).  Do not insert \(\mathcal X\) into \(\Gamma\), and do not
create a cross-space decision rule.

### Main theorem field

The I-stratum statement should begin:

> Fix a nonempty infinite standard Borel covariate space and the regularity
> tuple \(\rho\).  Under the sequential M1 interface, if
> \(0<v_-<B_0^2\), there exist
> \(0<c_\rho\le C_\rho<\infty\) ...

The conclusion remains
\(c_\rho(q+X)\le\mathcal R\le C_\rho(q+X)\).  The constants and all existing
pointwise-in-\(\rho\) caveats remain.  In particular, there is no
\(C_\rho<1\) correction.

## Scope after repair

| Component | Repaired scope | Change |
|---|---|---|
| I upper | Every fixed standard Borel space satisfying sequential M1 | Proof already uniform; headline theorem may state the narrower infinite field for matching. |
| I matching lower | Every fixed infinite standard Borel space | Finite spaces removed; all five lower families embed into the one fixed space. |
| E emptiness | Every fixed standard Borel space | No cardinality dependence. |
| S upper and point-mass outer lower | Every nonempty fixed standard Borel space | No cardinality dependence; can be stated as a separate boundary proposition if desired. |
| Finite spaces | Upper and E/S statements remain available, but the \(q+X\) matching I lower is withdrawn | Singleton counterexample must be disclosed.  No dimension-dependent replacement is claimed. |

## Required synchronized text changes

1. Abstract: insert “on a fixed infinite standard Borel covariate space” in
   the first theorem-domain sentence; retain known-budget, represented-class,
   pair-specific, constant-variance, expected-\(L_1\) limitations.
2. Setup/main quantifiers: replace the space sentence and M1 representation
   sentence by the exact text above; explicitly keep \(\mathcal X\) outside
   \(\Gamma\).
3. Theorem 1: add fixed-infinite and sequential-M1 premises; keep
   \(C_\rho<\infty\), Q1, and the rate unchanged.
4. Appendix A: replace product-topology “pointwise dense” with the
   per-element sequential condition; import the transfer lemma; delete the
   false claim that the matching theorem includes all finite spaces.
5. Appendix B: cite the transfer lemma at the represented comparator steps
   preceding (B.7) and (B.9), and at the countable difference-core calibration
   suprema.  No estimator formula or stochastic inequality changes.
6. Appendices C--F: replace the sentence that takes
   \(X\sim\mathrm{Unif}(G_m)\) as a change of ambient space by the fixed-space
   embedding: choose the predeclared injection, use the uniform law on its
   finite image, and extend characters by zero.  Amplitudes, probabilities,
   Gram identities, distances, and splice constants remain unchanged.
7. Appendix G: state that distinct component pairs are all on the same fixed
   infinite ambient space before maximum-to-sum assembly.
8. Appendix H: state that the point-mass saturation witness is placed on the
   fixed ambient space; no formula changes.
9. Appendix I: replace “retains every finite hard instance” by an explicit
   infinite-space richness statement; disclose that fixed finite spaces may
   have smaller minimax risk and are outside the matching I theorem.
10. Prior work/limitations: add BKW, calibrated-DML, and an explicit Gu field
    row; distinguish fixed ambient richness from an outer-space adversary.
11. Title: a title change is not logically required, but if the title implies
    arbitrary covariate spaces it must be qualified.  At minimum the abstract,
    setup, theorem, and limitations must carry the restriction.

## No silent scientific drift

X1 is a real assumption change, not a notational cleanup.  It is accepted
only because the lower mechanism needs dictionaries whose cardinality grows
with \(n\), and the exact embedding proves that infinitude is sufficient.  A
finite-space dimension-dependent law (X3) may be scientifically valuable but
is not required to certify this corrected theorem and is not authorized here.
