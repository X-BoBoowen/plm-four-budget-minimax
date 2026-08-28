# Native gate, specialization, and risk lift

After fatal gate 7, only the predeclared finite falsifier was executed.  From
the rational cycle center, standard `w`, `b`, and joint `wb` perturbations of
size `1/100000` were compared under `ACB` and `ABC` for one and two epochs.

`CERTIFIED FINITE` exact-rational results:

- one epoch: both orders have neuron-pair gates `(11),(11),(11)`;
- two epochs: both have `(11),(11),(11),(00),(11),(11)`;
- no neuron-specific gate split occurs;
- contribution vectors are already nonproportional at initialization, so
  terminal nonproportionality is not dynamically generated specialization;
- for the joint perturbation after two epochs,
  `risk(ACB)-risk(ABC)=-0.06664979938073232` in decimal rendering, so `ABC` is
  worse, not better;
- every statement is invariant under neuron permutation.

No finite certified escape box, positive-volume common subbox, gate split,
dynamic functional specialization, or positive risk advantage exists in the
evidence.  Longer exact-rational runtime failure is not interpreted as
mathematical failure.

**Verdict:** gates 8, 9, 10, and 11 are not cleared.  There is no native
functional lift.

