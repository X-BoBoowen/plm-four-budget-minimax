# Assumption audit

| Item | K1 use | Status |
|---|---|---|
| finite rational data | `x=(-1,0,1)`, `y=(-1,2,1)` | frozen/native |
| two-layer ReLU with biases | unchanged K0 model | frozen/native |
| squared loss, train all parameters | exact per-sample SGD | frozen/native |
| `ReLU'(0)=0` | equality convention | frozen; certificate uses strict gates |
| fixed rational step | `eta=1/4` | frozen |
| curriculum | `ABC/ACB`, repeated | frozen; no cyclic positive example |
| positive-proportional ratios | mathematical invariant set | not an initialization assumption for a full-space claim |
| normalization `sum c_j^2=m` | removes gauge | coordinate choice only |
| forced itinerary | used only for interval enclosure/control | justified by strict gate intervals for the base box |
| symmetric member | location of certified quotient | material limitation, not generalized |
| compact NHIM | not assumed | prerequisites not verified |
| favorable open initialization | unavailable | fatal gate 7/8 |
| neuron labels | unavailable | functional tests are permutation invariant |
| long-run persistence | not claimed | would not be the sole remaining bridge because a tube/native lift is also absent |

No optimizer, loss, activation, data grammar, width, sample count, seed family,
or source of oracle access changed after freeze.

