# Exact target and disposition

## LB1

No exact target is legal. The authority's explicit one-dimensional questions are
resolved, and no quantified source-derived high-dimensional residual can be
reconstructed. Instantiating an arbitrary random hypersurface would violate the
frozen source-derivation gate.

## LB2 frozen probe target

The primary lower-bound fork asks whether a natural finite family can have
controlled VC dimension, very large cardinality, and approximate-private sample
complexity on the source's `log|C|` scale.

The bounded probe tests the concrete mechanism

`large cardinality by taking direct products of finite thresholds`.

### Probe theorem

**Product-threshold knockout lemma (`EXACT PROOF`).** For all `k,N>=1`,

1. `|C_{k,N}|=(N+1)^k`;
2. `VC(C_{k,N})=k`;
3. if an insertion/deletion-private threshold learner exists with sample bound
   `m_thr`, then an improper (indeed proper) substitution-private learner for
   `C_{k,N}` exists with

   `n >= (2k/alpha) max{2m_0, 8 ln(2k/beta)}`,

   where

   `epsilon_0=epsilon/2`,

   `delta_0=delta/(1+exp(epsilon/2))`, and

   `m_0=m_thr(N;alpha/2,beta/(2k),epsilon_0,delta_0)`.

Thus at fixed legitimate privacy/accuracy/confidence parameters the class is
learnable with an iterated-logarithmic dependence on `N`, multiplied only by
the block factor `k` and standard logarithmic terms. In particular, choosing
`N=2^(2^k)` gives

`log|C_{k,N}| = Theta(k 2^k)`

while the displayed private upper bound is polynomial in `k` up to iterated and
ordinary logarithms. This mechanism cannot prove the source's requested
`Omega(log|C|)` lower bound.

## Paper-floor status

This theorem is a standard direct-product/parallel-composition consequence, not
a selected deep kernel and not a source-recognizable positive advance. Its role
is to kill a tempting construction mechanism exactly.

