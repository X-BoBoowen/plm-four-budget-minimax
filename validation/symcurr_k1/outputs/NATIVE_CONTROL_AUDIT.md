# Same-initialization native/fixed-gate audit

**Evidence:** `CERTIFIED FINITE` exact rational arithmetic at the displayed
rational center, not at the unknown algebraic cycle root.

From the rational center used by the interval certificate, each of the `w`,
`b`, and joint `wb` standard directions was perturbed by `+/- 1/100000` across
the two neurons.  The bad curriculum is `ACB`; the comparison curriculum is
`ABC`.  A matched control forces the native gate sequence seen on each run.

## One epoch

All three perturbation directions have gates `(11),(11),(11)` for both orders.
Native and forced-control parameters and risks agree exactly.  The risk ranges
over the three directions are:

| order | exact-rational value rendered as decimal |
|---|---:|
| bad `ACB` | `0.4922608319880046` to `0.4922608320011147` |
| comparison `ABC` | `0.7180833951239824` to `0.7180833952072067` |

Thus `risk(ACB)-risk(ABC)` is about `-0.225822563`, opposite the required
positive gap.

## Two epochs

All three perturbations and both orders have the neuron-pair itinerary
`(11),(11),(11),(00),(11),(11)`.  Native and forced-control results again agree
exactly.  For joint `wb` perturbation:

- `risk(ACB)=0.47837685688927944`;
- `risk(ABC)=0.5450266562700118`;
- `risk(ACB)-risk(ABC)=-0.06664979938073232`.

No run has a neuron-specific gate split.  Contribution vectors are already
nonproportional at initialization because the perturbation lies off
`C_+`; their later nonproportionality is therefore not a dynamically generated
specialization certificate.  Neuron swapping leaves every conclusion
unchanged.

Longer exact-rational attempts encountered denominator explosion and were
terminated.  They are neither a non-hit nor a mathematical obstruction.

