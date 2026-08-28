> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# R5-P04-C1 Matrix-Factorization / Convex-Regularization Review

## Matrix-factorization specialist

The main algebra is the classical identity
`min_{UV^T=X}(||U||_F^2+||V||_F^2)/2=||X||_*`, after a right whitening by
`V_S^{1/2}` and coefficient balancing. Expert contrasts impose factor width
`E-1`; they do not create a new induced norm. The finite simplex makes the
factor path more constrained, but T3 uses only a lower envelope and an
interior rank-one direction. I would classify the threshold as a standard
application.

## Convex-regularization specialist

The zero solution of a convex smooth loss plus a gauge is characterized by
the polar norm of the negative gradient. Here the polar is
`||2C V^{-1/2}||_op`, or the quotient/pseudoinverse version when singular.
Squaring gives the generalized eigenvalue. Equality and unique prediction
follow from strict convexity of the quadratic. These are standard KKT facts.

## Assessment

- Mathematical correctness: strong; independent proof and exact constants
  pass.
- Theorem novelty: insufficient.
- T5: valid constrained-radius example, not a general geometric theorem.
- T6: one-line PSD-order consequence.
- Recommendation: reject the current stack as a standard induced-regularizer
  application; do not infer a direct literal-source collision.

