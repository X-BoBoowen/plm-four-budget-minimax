# Exact Orientation Check Report

Run date: `2026-08-14`.

The pre-implementation test failed with
`ModuleNotFoundError: exact_orientation_check`, as registered. After the
minimal checker was added, all ten algebra/orientation tests passed.

For the exact fixture `primary=1/2`, `capacity=1/4`, `N=2`, and two Walsh
characters, full component enumeration and the closed form agreed:

| Orientation | Label | Enumerated chi-square | Closed form |
|---|---:|---:|---:|
| O | 0 | `1659842/848382129` | `1659842/848382129` |
| O | 1 | `1/536870912` | `1/536870912` |
| P | 0 | `15379058/1954686406201` | `15379058/1954686406201` |
| P | 1 | `32768/17592177655809` | `32768/17592177655809` |

All calculations used Python `Fraction`. This report certifies transcription
only; the analytic inequalities and minimax quantifiers are proved in the
theory files.
