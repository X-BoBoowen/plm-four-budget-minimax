# CA-F03-K0 Final Decision

## Accepted lineage state

`ACCEPT CA-F03-PD1 DESIGN REJECTION — DO NOT EXECUTE PD1` remains permanent.
K0 is a separately authorized new kernel; it does not amend PD1 or change the
immutable `CA-F03` formulation.

## Gate outcomes

- Gate A family legality and extremality: `PASS`;
- one-dimensional gradient-gap audit: `PASS` under explicit positive
  `L0,L2` assumptions;
- Gate B first-step mechanism: `PASS` — exponential gradient becomes
  polynomial while the point stays in the positive inner cell;
- C-N same-class counterexample: `NOT ESTABLISHED` and incompatible with the
  completed family-wide C-P certificate;
- C-P polynomial hitting: `PASS` with exact analytic evidence.

For every real `kappa>=10`,

```text
tau_kappa<=ceil(2^18(1+kappa)^2)
          <ceil(2^20(1+kappa)^4kappa^2)=T_kappa.
```

## Single terminal

`EXTREMAL FAMILY HAS POLYNOMIAL HITTING TIME — LOCAL MECHANISM SIGNAL ONLY`

## Scientific meaning

The clipped-tangent extremal family saturates the one-dimensional
gradient-gap inequality, yet the exact CA-F03 Adam rule survives it in
explicit polynomial time. The mechanism is: one boundary-crossing-scale
normalized step compresses `Theta(exp(kappa))` gradient to `Theta(kappa)`;
the second-moment memory costs only `O(kappa)` time; thereafter dyadic phase
adaptation gives a uniform inward direction often enough to hit in
`O(kappa^2)` iterations.

## Non-meaning and credit

This does not prove `CA-F03`, `CB-F03`, multidimensional convergence,
novelty, or an Adam/GD separation. It does not rule out a different
same-class counterexample. Locator evidence earns no proof credit. K0 earns a
local certified mechanism signal only; theorem, Idea, Program, abstract, and
paper credit remain zero.

## Only next PI decision

Whether to authorize **design only** of a separate full-class `CB-F03`
central-lemma proof probe, using K0 only as local mechanism evidence. This
does not authorize that probe's execution, a full proof, new family search,
literature retrieval, experiment, Idea, Program, abstract, or paper.
