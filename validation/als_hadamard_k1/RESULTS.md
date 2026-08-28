# ALS-HADAMARD-K1 bounded validation results

## Evidence boundary

The exact construction and spectrum are analytic claims. This validation
checks a `b=4,L=4` implementation and records a few preregistered floating
trajectories. It supplies no all-`b` theorem, invariant-neighborhood theorem,
random-initialization probability, or random-tensor transfer.

## Test-first record

1. Gate-A tests were written against a nonexistent module and produced the
   expected `ModuleNotFoundError`.
2. The minimum construction/audit implementation was added; `4/4` Gate-A
   tests passed.
3. Jacobian tests were then written against missing derivative routines and
   produced the expected import error.
4. The analytic derivative and finite-difference cross-check were added;
   `5/5` Jacobian tests passed.

Environment-launch failures before the standard-library test command were not
counted as test-first evidence.

## Exact rational certificate

For `(b,L,ell,s,r,k)=(4,4,2,8,16,32)`:

| Field | Exact value |
|---|---:|
| supported reconstruction maximum residual | `0` |
| squared relative loss | `1/2` |
| `Q odot R` Gram residual | `0` |
| `P odot R` Gram residual | `0` |
| `P odot Q` Gram residual | `0` |
| Gram eigenvalues | `1,1/4,1/4` |
| each Gram multiplicity | `32` |
| ordered `P,Q,R` update residuals | `0,0,0` |

A deliberately doubled first `P` column has nonzero reconstruction and
`P`-update residuals. Fraction and floating reports agree after casting.

## Analytic-Jacobian cross-check

- Three deterministic unit directions agree with a central difference at
  step `2e-6` to Euclidean error below `2e-7` in every returned factor.
- The analytic action is idempotent to error below `2e-11`.
- Missing-half and cross-block single-mode directions are killed to below
  `1e-12`.
- A CP scaling tangent is fixed to below `2e-11`.
- The closed multiplicities are `1:256` and `0:1280`, summing to the full
  parameter dimension `1536`.

These are floating consistency checks, not eigenvalue certificates. The
certificate comes from the exact idempotence and dimension proof.

## Bounded trajectory diagnostics

Exactly four perturbation types were used at `epsilon=10^-3` and `10^-2`, for
six sweeps: missing triple, cross-block triple, seeded ambient, and finite
scaling gauge. The three nongauge cases returned numerically to fixed residual
at roundoff by sweep two; the scale-gauge case remained fixed. The minimum
observed Gram eigenvalue was approximately `0.24914` or larger.

This observation is consistent with zero transverse derivative. It is not
used to prove forward invariance, nonlinear contraction, or a basin, and a
trajectory non-hit is not a falsifier certificate.

## Validation verdict

`9/9` bounded unit tests pass after their recorded implementation-level
failures. Exact/floating labels are preserved. No K0 grid, random tensor,
random initialization study, GPU run, automatic differentiation, solver
search, or algorithm variant was used.
