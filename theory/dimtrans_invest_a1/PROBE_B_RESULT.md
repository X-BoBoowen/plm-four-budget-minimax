# Probe B result — general `S_d` two-level orbit audit

## Exact finite result

The exact reduction in `GENERAL_SD_ORBIT_FORMULATION.md` was evaluated for
`d=4`, every `4<=n<=40`, and every frozen rational grid mass

\[
 a={j\over64n},\qquad 1\le j<16n.
\]

This is 12,987 exact rational cells.  Each cell checks all balanced orbits
`s=0,...,n` and all exact rational lower-envelope breakpoints.  No floating
optimizer selects a cell or certifies a value.

The grid best has two regimes:

| `n` | grid-best active orbits | exact pattern |
|---|---|---|
| `4,5` | `(1,2)` | `a=15/(32n)`, strict above benchmark |
| `6,...,15` | `(1,2)` | `a=31/(64n)`, strict above benchmark |
| `16,...,40` | `(0,1)` | `a=1/(8n)`, exactly `1/(2n-1)` |

The strict grid gap decreases from `16/9345` at `n=4` to `4/754261` at
`n=15`.  From `n=16` onward, the frozen grid maximum equals the benchmark.
These are maxima over the frozen **finite grid**, not over continuum `a` and
not over nonsymmetric masses.

At `n=4` the grid-best point value is `193/1335`, which exceeds the K0/A0
point value `263/1824` by exactly `103/270560`.  Hence the specific accepted
K0 mass family is not even pointwise-best within this frozen symmetric grid at
the first cell.  This refutes the narrow P3 conjecture that the displayed
`c_n` itself could be the global exact value without changing its lower
family; it does not identify the global optimizer.

## K0-continuation diagnostic

Substituting the accepted K0 mass formula into fixed `d=4` gives:

- the accepted strict value `263/1824` at `n=4` with active `(1,2)`;
- exact benchmark equality for `5<=n<=15`, active `(0,1)`;
- values below the benchmark for `16<=n<=40`, active `(0)`.

Thus the diagonal `d=n` formula does not transfer into a fixed-dimension
strict family merely by retaining its mass expression.

## Frozen formula promotion

The predeclared priority selects the longest consecutive active-orbit tuple.
It promotes exactly one finite-grid structure:

\[
 a={1\over8n},\qquad (s_1,s_2)=(0,1),\qquad
 C_{4,n}(a)={1\over2n-1},\quad 16\le n\le40.
\]

Status: `EXACT ON THE FROZEN FINITE RANGE ONLY`.  It is not continuous with
the K0 point at four and contains no strict high-side signal.  Because no one
promoted structure is stable on every `4<=n<=40`, the optional proportional
ratio gate did not fire and none of the six optional pairs was examined.

## Package implications

- **P1:** the two-level high-side mechanism is not uniform in `n`; after
  `n=15` the frozen evidence reverts to the one-dimensional benchmark.  This
  does not refute `F(4,n)>2n/(2n-1)`, but it removes the proposed single
  bridge that was meant to make that statement plausible.
- **P2:** no proportional-dimension evidence was generated; its gated cells
  were correctly not opened.
- **P3:** the current `c_n` family is already not pointwise-best at `n=4`;
  the larger pointwise envelopes still do not control all masses or give a
  global diagonal upper bound.
- **P0:** the accepted diagonal lower family remains unchanged.

**Machine artifact:** `validation/dimtrans_invest_a1/output/probe_b.json`.
