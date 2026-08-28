# Phase 1R5A Direct-Collision Screen

## Field map

| Object | Input | Access | Quantifiers | Target | Guarantee/certificate | Finite object | Collision disposition |
|---|---|---|---|---|---|---|---|
| `R5-O01` | ridge/linear training set plus validation functional | full data and exact linear solve | fixed finite dataset | ordering/sign of exact deletion versus local IF | pairwise sign equality | inverse Gram matrix, residuals, leverages | no literal iff theorem found; Allen/PRESS already gives the exact deletion formula, so the remaining claim is standard sign comparison: `CLOSE — STANDARD MATHEMATICS` |
| `R5-O02` | finite linear/quadratic samples and ordered SGD steps | exact trajectory and replay/counterfactual | fixed horizon, all adjacent order swaps | stage/order dependence of attribution | zero/nonzero affine commutator on reachable vectors | finite matrix products | external recurrence work is close but not exact; the native separator is the previously rejected R2-G03 affine order/commutator object: `CLOSE — HISTORICAL REOPENING` |
| `R5-O03` | known finite-state probability vectors with interval error | state-indexed probability intervals | every distribution in a rational box | top-`p` support identifiability | finite ordering and cumulative-threshold feasibility | rational polytope and deterministic tie rule | no direct collision claimed; once state access is declared, the entire question is robust sorting/LP feasibility: `CLOSE — STANDARD MATHEMATICS` |
| `R5-O04` | fixed-length acyclic DFA language | positive examples with NSP prefix labels | polynomial-state class, PAC efficiency | whether richer NSP labels remove DFA learning hardness | padded reduction and cryptographic hardness | explicit finite `A -> A^oplus` | exact: Bhattamishra et al. Theorem 3.4 and Corollary 3.4.1 share input, access, quantifiers, target and guarantee: `CLOSE — DIRECT COLLISION` |
| `R5-O05` | finite quadratic bilevel problem and `K` inner reverse steps | exact derivatives/matrices | fixed `T,K` and step size | whether truncated hypergradient is a descent direction | sign of `h_K^T grad Phi` | finite matrix products | Shaban Lemma 3.2/Theorems 3.3--3.5 supply nearby positive/failure results; the exact fixed-instance fork is merely one matrix sign: `CLOSE — STANDARD MATHEMATICS` |
| `R5-O06` | lower-level `p`-uniformly convex finite polynomial near degenerate optimum | exact derivatives and declared lower solution | local limit at the lower optimum | differentiability/existence of generalized hypergradient | vanishing-order iff condition | coordinate power map and finite polynomial coefficients | exact: Wu et al. Lemma B.6 states the necessary-and-sufficient condition and Theorem 4.1 supplies the hypergradient formula: `CLOSE — DIRECT COLLISION` |

## Exact collision details

### `R5-O04`

Bhattamishra et al. Lemma 3.3 constructs `A^oplus` so that all early NSP labels
are uninformative and the final label recovers the original classification.
Theorem 3.4 transfers any efficient positive-example NSP learner to a standard
PAC learner for the same fixed-length acyclic-DFA class; Corollary 3.4.1 invokes
Kearns--Valiant cryptographic hardness.  This is not merely adjacent regular-
language work: it is the proposed access question with the desired finite
paired construction.

### `R5-O06`

Wu et al. Lemma B.6 fixes `alpha=1/(p-1)` and proves differentiability of the
composed upper term at the degenerate point iff

`||grad h(y)|| / ||y||^(p-2) -> 0`.

Theorem 4.1 then gives the generalized implicit hypergradient and its Hölder
smoothness.  Renaming the condition as a stable/unstable truncated-
hypergradient boundary would collide at input, target and certificate.

## Qualified noncollisions that still close

`R5-O01`, `R5-O03` and `R5-O05` are not awarded novelty from the absence of an
identical title-level theorem.  Once their native inputs are fixed, their two
outcomes are direct evaluations of a known exact formula, a finite sorting/LP
cell, or a matrix inner-product sign.  Their residual content is standard
mathematics below the ICLR floor.  `R5-O02` is closed by project history before
an external noncollision could matter.
