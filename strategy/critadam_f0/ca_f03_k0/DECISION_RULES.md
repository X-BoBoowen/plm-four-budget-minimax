# CA-F03-K0 Gate and Terminal Rules

## Gate A — family legality: `PASS`

All ten required clauses pass. The primitive is full-domain finite,
lower-bounded with unique minimizer zero, globally `C1`; its gradient is
locally absolutely continuous; the a.e. Hessian inequality holds with
equality in the tangent cell; endpoint derivatives match; the exact gap is
`kappa`; the initial gradient is `M_kappa`; and `epsilon=1` lies in the
immutable quantifier range.

The independently proved one-dimensional `(GG)` is valid for finite
lower-bounded `C1` functions with locally AC derivative, positive `L0,L2`,
and the a.e. growth inequality. The family saturates it throughout the inner
cell.

## Gate B — first-step scale mechanism: `PASS`

The exact displacement is exponentially larger than the Riccati boundary
layer but remains an inward inner-cell step. It transforms
`M_kappa=Theta(exp(kappa))` into

```text
40(1+kappa)<g_kappa(x_2)<65(1+kappa).
```

No full-trajectory conclusion is inferred from this gate alone.

## Gate C-N — same-class counterexample: `NOT ESTABLISHED`

No locator point displays a trap, but that non-hit has zero negative
evidentiary force. More decisively, the exact C-P proof covers every
`kappa>=10`, so this frozen family cannot satisfy C-N.

## Gate C-P — polynomial family hitting: `PASS`

The exact phase certificate proves

```text
tau_kappa<=P_0(kappa)=ceil(2^18(1+kappa)^2)<T_kappa
```

for every real `kappa>=10`. It explicitly includes bias correction, decay of
the exponential initial second moment, positive monotone motion, phase
adaptation, denominator bounds, diminishing steps, endpoint branches,
`kappa=10`, and `kappa->infinity`.

## Evidence and stopping rule

C-P is supported by `EXACT_ANALYTIC` evidence. Locator results remain
`FLOATING_LOCATOR` and are not premises of the proof. Since a permitted C-P
certificate is complete, K0 stops; no interval code, second family, `CB-F03`
proof, or full-horizon simulation is authorized.

## Controlling terminal

`EXTREMAL FAMILY HAS POLYNOMIAL HITTING TIME — LOCAL MECHANISM SIGNAL ONLY`

This terminal neither proves nor selects the full `CA-F03` theorem. It makes
only a later PI decision about designing a separate `CB-F03` central-lemma
probe eligible.

