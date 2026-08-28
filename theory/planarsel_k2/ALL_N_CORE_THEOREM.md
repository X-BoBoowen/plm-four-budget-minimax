# All-n core theorem audit

## Certified scope

K2 certifies two statements:

1. for every `n>=4`, all ordered masses with smallest coordinate
   `p_2<=1/(2n)` satisfy (CD);
2. for `n=4`, the remaining core `C_4` also satisfies (CD) through a one-cell
   exact four-count atlas.

Together with the inherited `n=2,3` results and matching lower bounds, this
proves the new exact fixed-budget identity

\[
F(2,4)=\frac87.
\]

## Missing universal implication

For arbitrary `n>=5`, the remaining quantified obligation is

\[
\forall p\in\mathcal C_n\quad
\exists\alpha\in\Delta(\Gamma_n),\ |\operatorname{supp}\alpha|\le4:
\quad
\sum_q\alpha_q(q-p)(q-p)^T\preceq\frac{M(p)}{2n-1}.
\tag{U}
\]

No finite collection of basis templates with exact sign regions and a proof
of continuous union coverage was obtained for (U).  Pointwise rational basis
extraction and the extended falsifier cannot discharge the two alternating
quantifiers.

## First exact generalization failure

The one-cell `n=4` basis has a natural arbitrary-`n` analogue, but at
`n=5,p=(9/20,2/5,3/20)` its solved extreme-count coefficient is `-1/24`.
Therefore the exact `n=4` formula cannot be promoted unchanged.  Other
pointwise certificates exist at that mass, so this is not a failure of (CD),
only the first exact basis-switch obligation.

## Selector status

- rare regime, every `n`: two counts, constant work after one floor operation;
- complete `n=4`: four counts, constant work after sorting;
- `n>=5` core: no globally certified selector.

## All-budget verdict

The all-budget conjecture remains unproved and unrefuted.  The extended exact
finite falsifier finds no counterexample for `n=4,...,20`, but its non-hit is
not used in the theorem.  The complete result therefore stops at the frozen
Terminal-C boundary rather than claiming Terminal A.

