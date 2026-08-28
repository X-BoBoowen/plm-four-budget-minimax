# Rational interval certificate for the ACB two-epoch object

**Evidence:** `CERTIFIED ALGEBRAIC / INTERVAL` together with the exact analytic
transport theorem.

## Frozen object

- data: `x=(-1,0,1)`, `y=(-1,2,1)`;
- order: `ACB=(0,2,1)`, repeated twice;
- `eta=1/4`; forced strict itinerary `111011`;
- rational center
  `a=1548658995036119/2500000000000000`,
  `w=6208107631533589/10000000000000000`,
  `b=6832382778030779/10000000000000000`;
- rational box radius: `1/100000` in each base coordinate.

## Krawczyk inclusion

The Krawczyk image is strictly inside the defining box:

| coordinate | certified image |
|---|---|
| `a` | `[0.6194635707433419, 0.6194636252855534]` |
| `w` | `[0.6208107301705607, 0.6208107961361569]` |
| `b` | `[0.6832382520448518, 0.6832383035613041]` |

Thus the cycle equation has a unique root in the rational box.

The six gate intervals are

```text
[ 0.062407514649719,   0.062447514649719]
[ 1.304015592821993,   1.304082489090881]
[ 0.430219152535887,   0.430281674948873]
[-0.100498529941539,  -0.100320923246069]
[ 1.302522130070993,   1.302699736766463]
[ 0.520292819188396,   0.520509241606785]
```

They certify the declared itinerary without a zero gate.  The empirical-risk
enclosure is `[0.4783470563178821,0.4784066590735481]`, hence strictly positive.

## Base/tangent contraction

The interval characteristic polynomial of the base two-epoch derivative has
coefficient enclosures

```text
1,
[-1.364932661502410,-1.363174047416239],
[ 0.532453807617092, 0.536109263218468],
[-0.049843563065206,-0.049068344303137].
```

Recursive Schur margins are at least
`0.9501564369347938`, `0.5282950495062172`, and
`0.05996306295116801`, so every enclosed base derivative is strictly Schur
stable.

## Transverse quotient contraction and unit audit

At the exact periodic root, the analytic neutral-transport identity supplies
the exact invariant unit line.  The interval transverse cubic encloses

```text
1,
[-2.539869282315209,-2.539462416452948],
[ 2.094637057691664, 2.096172478434416],
[-0.555972472703260,-0.555505357597570].
```

Synthetic division is justified by the exact invariant-line theorem at the
actual root, not by deleting a floating root.  The quotient quadratic is
enclosed by

```text
1,
[-1.539869282315209,-1.539462416452948],
[ 0.554767775376455, 0.556710061981468].
```

Its recursive Schur margins are at least `0.4432899380185321` and
`0.004248764624644091`.  Evaluation at one lies in
`[0.01489849306124556,0.01724764552852022]`, excluding an additional quotient
unit root.  Consequently the transported unit multiplier is algebraically
simple and has no Jordan chain at the exact root.  The raw interval cubic
remainder at one straddles zero because of dependency; it is not used as an
exact-root certificate.

## Scope

This proves a unique strict positive-risk symmetric base orbit, contracting
base dynamics, and quotient-normal contraction at the symmetric member of the
lifted proportional family.  It does not certify uniform normal contraction
over the full ratio family, nonlinear remainder domination, or a full-space
open tube.

