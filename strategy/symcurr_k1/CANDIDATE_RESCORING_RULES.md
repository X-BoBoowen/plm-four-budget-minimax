# SYMCURR-K1 candidate rescoring rules

**Frozen:** `2026-08-12T14:59:54.1231063+08:00`.

## Eligible records

Rescore only K0's strict positive-risk symmetric returns generated from:
`d=1,m=2,n=3`, `x=(-1,0,1)`, the existing 120 nonconstant label triples,
`eta in {1/8,1/4,1/2,1}`, orders `ABC/ACB`, existing K0 seeds, and one/two
epochs.  Existing search may be rerun to recover records; no new candidate
generator or expanded grammar is legal.

## Per-candidate record

Record separately:

1. evidence class;
2. cycle residual;
3. strict gate itinerary and minimum margin;
4. tangent product `T_C` and its stability status;
5. full transverse product `M_C`;
6. exact transported unit direction;
7. proof that this direction is tangent to `C_+`;
8. quotient/normal representation and well-definedness residual;
9. quotient characteristic data and spectral radius;
10. unit-root algebraic multiplicity, geometric multiplicity, Jordan chains,
    and tangent--normal coupling;
11. empirical risk;
12. order and period.

The K0 rule `rho(M_C)=1` is not a K1 rejection by itself.  The unit root may be
removed only through a proved invariant quotient, never by numerical deletion.

## Promotion and stopping

A candidate can enter exact certification only if it is strict, positive risk,
base/tangent contracting on the relevant leaf, has a well-defined quotient,
has no unresolved Jordan coupling, and has quotient-normal multipliers strictly
inside the unit disk.  Newton output and floating spectra remain `HEURISTIC`.

If no candidate is certified, the result is not an impossibility theorem; it
is a fatal failure of this bounded positive kernel.  Once any fatal gate is
proved, no grammar expansion or replacement candidate is permitted.

## Same-initialization comparison

The good curriculum must use the same data, step, initial parameter, and
predeclared tube/subbox.  Neuron permutation, positive proportional rescaling,
or different `c_j` values do not constitute specialization.  Risk and
contribution-vector comparisons use exact or certified interval arithmetic.
