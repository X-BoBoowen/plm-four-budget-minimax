> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# PLM-4B-UPPER-R3 Constant-Dependency Audit

## Scope

The audit checks only frozen estimator constants, C01--C20, the DAG, and all
constant-bearing proof lines. It does not credit finite checks as proof.

## Findings

1. The 17 DAG nodes are in a valid topological order. Every edge points from
   a lower-numbered node to a higher-numbered node.
2. All base quantities are fixed model regularity constants. No node depends
   on `n,a,s,b,t,P` or a concrete class.
3. `K_d>=64 sqrt(K_lambda)` and the final definition of `eta` imply
   `d>=K_d bar_r` on safe cells and `lambda<=1/16`.
4. `bar_r>=C_rad h_n`, `d<=B_all` and `tau=n^-12` give the registered
   tolerance bound without a lower-bound failure at zero budgets.
5. O/R comparator, objective, calibration and noise constants are chosen
   before `K_lambda,K_d,eta`; none is enlarged downstream.
6. The reporting coefficient in the global theorem is an arithmetic
   expression of frozen nodes, not a new estimator choice.
7. Amendment M-001 changes only the continuity justification and creates no
   constant edge.

## Strongest attack

The symbolic values are deliberately enormous and unsuitable for numerical
use. That is not a mathematical failure because R3 asks only for finite
uniform existence. A failure would require a hidden dependence or cycle;
none is present in the written inequalities.

## Verdict

`CONSTANT DAG PASSES; NO CYCLE OR PROBLEM-DEPENDENT CONSTANT FOUND`.

