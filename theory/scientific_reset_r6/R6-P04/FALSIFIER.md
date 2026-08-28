# R6-P04 Frozen Falsifier

## One-sided attacks

1. **Standard-algebra attack:** if B1 follows only by composing the four affine branch maps in `STANDARD_REDUCTION_AUDIT.md`, label it standard rather than a signal.
2. **Symmetry/assignment attack on B2:** take width `r=k=2` and two separated feature cones. Initialize the two ReLU neurons identically. Under deterministic full/batch contribution of any presented example, neuron-exchange symmetry preserves equality of their weights. Test whether the frozen assumptions alone can guarantee that different neurons acquire different feature cones. If not, scalar edge margins do not compose without an extra symmetry-breaking/coverage assumption.
3. **Boundary attack:** test exact-zero iterates separately; the strict theorem may not claim them.

The symmetry attack is a legitimate falsifier only if it respects finite width, separated cones, strict nonzero activation margins, fixed initialization and the same one-pass SGD. It does not assert that random initialization would fail; random initialization is not part of the frozen target.

## Execution

### Attack 1 — succeeds

Every B1 clause follows by composing the four predeclared affine branch maps. The exact result is fully represented by a one-dimensional switched system. It is correct but fails the positive-signal standard-reduction condition.

### Attack 2 — succeeds

For width two with identical initialization, neuron-exchange symmetry preserves `w_1=w_2` for every example order. On the signed inputs `+1` and `-1` with target `1`, the diagonal family has average loss at least `1/4`, while `(1,-1)` has zero loss. Scalar crossings move both neurons together and cannot allocate them to distinct cones. B2 therefore needs a new symmetry-breaking/coverage assumption and fails under the frozen assumptions.

### Attack 3 — succeeds against the predeclared numeric label

For the frozen tuple `w0=c=1`, `eta=1/2`, the first A update is

`(1-eta)w0-eta c=0`.

It is exactly the excluded boundary, not the claimed `k_*=2` crossing. The general analytic target remains coherent, but the predeclared “known positive” test was wrong and was not retroactively edited.

**Falsifier disposition:** two mathematical attacks and one protocol-test attack certified; no search non-hit is used.
