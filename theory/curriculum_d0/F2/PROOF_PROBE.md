# F2 proof probe

## Candidate object

For a frozen initialization region, dataset, update rule, and curriculum
prefix, the tested access signature records the strict signs of every
neuron–example preactivation at every prefix state.  A point signature is
finite and non-circular because its states are generated forward from declared
inputs.  A region-level version, however, requires exact semialgebraic image
propagation; listing future reachable signs without that propagation would be
circular.

## Positive-measure dead region — EXACT PROOF

For `x in {0,1}`, every `w in [-2,-1]`, `b in [-2,-1]`, and any
`a in [1,2]` gives `wx+b<0` for both examples.  Hence all three parameter
gradients of that neuron vanish at every visit, under every curriculum.  The
box has positive volume and is a permanent-death certificate.  It is not a
curriculum-specific discovery; it is the standard dead-ReLU invariant region.

## Revival and step-size boundary — EXACT PROOF

At `(a,w,b)=(1,1,-1/2)`, sample `A=(1,2)` changes the bias so that the
initially dead sample `B=(0,0)` has
`z_B^+=-1/2+3 eta/2`.  Thus another example revives access for `eta>1/3`,
does not revive it for `eta<1/3`, and hits the derivative-zero boundary at
`eta=1/3`.  The mechanism uses shared bias and the trainable output coefficient,
not an externally assigned neuron label.

## Equal access, unequal function — EXACT PROOF

Use `(a,w,b)=(1,1,1)`, `eta=1/4`, `A=(0,1)`, `B=(1,0)`.  Every prefix in
both orders has the identical all-active binary access signature.  Nevertheless

```
AB: theta=(0,1/2,1/2), risk=1/4;
BA: theta=(1/8,1/2,1/2), risk=229/1024.
```

Therefore binary activation access is not sufficient for terminal function or
risk; within-cell residual magnitudes and noncommuting polynomial updates
matter.

## Unequal access, equal function — EXACT PROOF

On `D={(0,1),(1,1)}`, neuron 1 with `(a,w,b)=(1,0,1)` fits both examples
exactly.  Add a second neuron with output weight `a_2=0` and choose either a
strictly active or a strictly dead `(w_2,b_2)`.  Predictions are exactly one,
all residuals and updates are zero, yet the second neuron's access relation is
different.  Hence binary access is not necessary for the represented dataset
function.  This is an exact identifiability counterexample, not a
positive-measure claim.

