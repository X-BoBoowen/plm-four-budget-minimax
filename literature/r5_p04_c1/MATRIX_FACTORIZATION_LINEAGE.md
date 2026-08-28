# Matrix-Factorization and Convex-Regularization Lineage Verdict

## 1. Variational identity

Srebro--Rennie--Jaakkola (2004), Lemma 1, and
Salakhutdinov--Srebro (2010), Eq. 4, explicitly state

`||X||_*=min_{X=UV^T} (||U||_F^2+||V||_F^2)/2`.

Rescaling the factors by the frozen coefficients and substituting
`X=W V_S^{1/2}` yields C1's

`sqrt(2mu lambda)||W V_S^{1/2}||_*`

without a new lemma. The contrast condition only sets the available factor
width to `E-1`, exactly the kind of rank constraint made explicit by
Dinuzzo--Fukumizu.

## 2. Zero threshold

Zhou--Zhao derive the nuclear-regression zero solution at a spectral-norm
threshold directly from the dual/KKT system. Applying the polar of
`W -> ||W V^{1/2}||_*` gives `||Z V^{-1/2}||_op`; inserting the task gradient
`-2C` and coefficient `sqrt(2mu lambda)` yields the frozen
`lambda_c=(2/mu)rho(C^T C,V)` by one line of algebra.

The singular branch is the standard polar of a seminorm/gauge: the polar is
infinite unless the dual variable annihilates the primal nullspace, and uses
`V^{dagger/2}` on the quotient. Vinyes--Obozinski supplies the general
atomic-gauge/polar framework. No inspected source prints the exact C1 singular
formula, but no nonstandard bridge is required to obtain it.

## 3. Constraints and globality

Haeffele--Young--Vidal place factor penalties, projective tensor norms,
nonnegativity, and product-level convexity in one established framework.
The C1 simplex prevents global equality with the convex trace norm, but T3
does not need that equality:

- sufficiency uses the convex penalty only as a lower envelope;
- necessity uses a rank-one direction and the uniform gate's interior.

These are transparent restriction/interiority arguments. T5 correctly shows
that a bounded factor polytope changes the regularization path, but NMF,
structured factorization, atomic gauges, and modern connectivity results make
the general phenomenon standard rather than a paper-level surprise.

## 4. Phase-transition lineage

Lesieur--Krzakala--Zdeborova and Kang--Oh analyze genuine symmetry-breaking
phase diagrams, but in Bayes/teacher-student large-system models with state
evolution/free energy and sample/noise drivers. They do not directly collide
with T3. They do show that calling a zero-KKT breakpoint a “phase transition”
does not itself create a distinct theorem.

## 5. Verdict

- No single primary source states all frozen T1--T6 in MoE notation.
- T3's mathematical mechanism is nevertheless a **standard corollary** of
  the classical factor variational identity plus the nuclear-norm zero-KKT
  condition.
- The exact right weight, coefficient, singular quotient, and finite-expert
  transfer require careful bookkeeping, not a new proof mechanism.
- Therefore the lineage supports H0 over H2. It does not by itself trigger a
  single-paper direct-collision claim; the controlling issue is a standard
  application below the contribution floor.

