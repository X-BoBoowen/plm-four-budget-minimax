# R5-P04-C1 Exact Validation

## Evidence policy

The executable audit uses only Python's exact `fractions.Fraction` arithmetic.
No floating-point number participates in a branch or certificate. The code is
a bounded certificate generator for the declared fixtures, not a general
matrix solver and not a substitute for the analytic proofs.

Allowed labels are `EXACT`, `CERTIFIED`, `HEURISTIC`, and
`NON-HIT — ZERO EVIDENCE`. All successful results below are `EXACT`. No
heuristic or non-hit supports a theorem.

## Test-first record

1. With no `exact_audit.py` present, the final dependency-clean test file was
   run and failed exactly with
   `ModuleNotFoundError: No module named 'exact_audit'`.
2. The minimal exact module was then created.
3. Eight tests ran and passed in 0.002 seconds on the recorded run.

The system `python` alias and an unavailable SymPy dependency caused two
earlier environment errors. They were not counted as the RED test and carry
no scientific meaning; the final implementation uses the bundled Python and
no third-party package.

## Coverage map

| Requirement | Exact fixture/check |
|---|---|
| `r,d=1` | symmetric two-support scalar moments and threshold |
| `r,d=2` | diagonal task/scope pair and nontrivial resolvent gain |
| `r,d=3` | tetrahedral repeated-eigenvalue population and unequal four-support population |
| `E=2` | rank-one onset and scalar simplex radius |
| `E=3` | multiplicity `q(E-1)=6` and rank budget `<=2` |
| support 2 | `{-1,+1}` |
| support 3, unequal | `{-2,0,+2}` with `(1/8,3/4,1/8)` |
| support 4 | tetrahedron; and unequal `(1,2,3,4)/10` centered construction |
| nonsingular `V` | identity/positive diagonal cases |
| singular finite | `M=V=diag(1,0)` |
| singular infinite | `V=diag(1,0)`, `M=I_2` |
| repeated eigenvalue | `M=V=I_3`, multiplicity three |
| rank-limited | `rank(I_3)=3>E-1=2` for `E=3` |
| simplex boundary | T5 support-three radius `1/2`, optimum `x=1/4` |
| below/equal/above | `lambda=1,2,3` at `lambda_c=2` |
| variational constant | weighted nuclear value `13`, both factor/induced costs `104` |
| F0 resolvent bound | exact profiled gain no larger than `(2/mu)||CK||_F^2` |

## Commands

Use the bundled Python executable recorded by the Codex workspace runtime:

`python.exe -m unittest discover -s validation/r5_p04_c1/tests -v`

`python.exe validation/r5_p04_c1/code/exact_audit.py`

The absolute runtime path is environment-specific and is not embedded in the
certificate logic.

