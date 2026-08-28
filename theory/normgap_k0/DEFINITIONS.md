# NORMGAP-K0 definitions

## Frozen problem

Let an encoded source instance have bit length `N`.  A legal steering instance
has dimension `D=poly(N)`, a base law `p` supported in the Euclidean ball of
radius `C=poly(N)`, and

\[
 A=-\lambda uu^\top\preceq0,\qquad \lambda>0,\qquad
 \operatorname{rank}(A)=1.
\]

The target is

\[
 p_A^\star(dx)=Z_A^{-1}\exp(x^\top A x)p(dx),\qquad
 Z_A=\mathbb E_p\exp(X^\top A X).
\]

For explicit integer `u` and rational `lambda`, the input measure used in this
kernel is

\[
 n_{\rm in}=D+\sum_i\operatorname{bitlen}(u_i)
 +\operatorname{bitlen}(\lambda)+\operatorname{bitlen}(1/\varepsilon).
\]

The spectral norm is a numerical parameter:

\[
 \|A\|_2=\lambda\|u\|_2^2.
\]

`poly(||A||_2)` and `poly(log ||A||_2)` are therefore different runtime
claims.  A matrix may have a polynomial-length binary encoding while its norm
is exponential in that encoding length.

## Source noising and score access

For `sigma in (0,1)`, write `a_sigma=sqrt(1-sigma^2)` and let `p_sigma` be the
law of

\[
 a_\sigma X+\sigma G,\qquad X\sim p,\quad G\sim N(0,I_D).
\]

The source interface returns `s_sigma(x)=grad log p_sigma(x)` at an arbitrary
real query `(sigma,x)`.

Two machine models are kept separate.

1. **Source/exact-real oracle model.** One oracle response is an exact real
   vector and its internal arithmetic cost is not charged.
2. **Tolerance-oracle Turing refinement.** A rational query and precision `k`
   must receive a rational vector within `2^{-k}` in time polynomial in `N`,
   `k`, and the query encoding length.  Output length is charged.

The second model does not follow from the first for an arbitrary adaptive
sampler.  In particular, a sampler may branch on an exact response unless a
finite-precision or robustness theorem is part of its specification.

## Accuracy and complexity target

The hardness accuracy is the source constant `W_2<=1/4`.  A positive result
must keep `D,C,||A||_2,1/epsilon` polynomial in `N`, simulate the base-score
interface legally, and give a polynomial-time decoder with a BPP probability
gap.  The desired contradiction is specifically against runtime

\[
 \operatorname{poly}(D,C,\|A\|_2,1/\varepsilon).
\]

## Evidence vocabulary

- `EXACT PROOF`: complete mathematical argument in the stated model.
- `SOURCE THEOREM`: quoted from an inspected primary theorem/proof.
- `CERTIFIED FINITE`: exhaustive or exact finite computation only.
- `CONDITIONAL`: depends on an explicit unproved assumption.
- `HEURISTIC`: diagnostic evidence only.
- `NOT PROVED`: no theorem credit.

## Scope boundary

No conclusion below concerns approximate scores, PSD rewards, rank above one,
practical guidance heuristics, experiments, or a fixed named sampler.  A
special-case hypercube algorithm is not an arbitrary-base steering algorithm.

