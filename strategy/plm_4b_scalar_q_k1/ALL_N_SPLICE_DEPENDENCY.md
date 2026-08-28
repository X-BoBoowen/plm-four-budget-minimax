# All-n Splice Dependency

Frozen at: `2026-08-24T15:09:51.1611266+08:00`

Status: `FROZEN BEFORE K1 DERIVATION`

## Consumers of the scalar witness

K1 must audit, without redesigning them:

- P scalar branch when `s^2<q` or `n<16`;
- O scalar branch when `t^2<q` or `n<16`;
- M scalar branch when `(s∧t)^2<q` or `n<16`;
- the `ab` small-product branch;
- maximum-to-sum assembly;
- all-zero budget faces;
- equality at every splice boundary.

Here `q=n^{-1/2}` and the total sample size is `2n`.

## Required invariant

If the repaired scalar expected-loss constant is `c_{q,rho}`, every consumer may pay only a universal numerical factor already present in its frozen proof route.  The repaired constant must remain:

- strictly positive;
- dependent only on fixed `rho`;
- independent of `n,a,s,b,t,Gamma,P`;
- compatible with zero approximation/complexity budgets through legal singleton public classes;
- valid on both strict and equality splice faces.

The headline budget exponents and the definitions of P, O, M, and `ab` are frozen.  Failure of one branch cannot be hidden by maximum-to-sum assembly.
