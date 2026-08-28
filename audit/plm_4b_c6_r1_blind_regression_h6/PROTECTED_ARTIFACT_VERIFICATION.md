# Protected-artifact verification

The controlling artifacts were verified before derivation and again after
build and package finalization.

| Artifact | SHA-256 | Result |
|---|---|---|
| Master-R8 PDF | `9B7EFF3546F43047E1CE5F366831C741C97DB4F3512469DEF49BA64893D9DC0A` | MATCH |
| Candidate-C6 PDF | `53ADA5994300F31A912E23CC1CE4107E4D349FAFF06329DD3161583FBF2AB9E3` | MATCH |
| C6 final decision | `D0F1DFE3F060048310D48AED50D5E517FC9DA4CD96D8E2556115B00208EBC267` | MATCH |
| C6 proof import audit | `A4F78D50CAD26C0F73AA1DB61BD6DBACCE5A4A66613031F92DEDEAB75922F30B` | MATCH |
| C6 source verification | `4445C7EF7BCA77EC5138D6284E35E1342781AD8446A7D4726861060C07E93B30` | MATCH |
| C6 test report | `3B600EDB35468C81D281ECEB429EA4B3C3A59DB3E871E8D67757A3DCBD73433F` | MATCH |
| C6 Reviewer-2 report | `C6E2BB928C23E641BAEBA70BFB8410A7FBD2EC58E83D89DBECDBC2E665362BE0` | MATCH |
| Canonical bibliography | `B2E428B79BC5E8C6F2984BFE747E7583DE0DDAA787A3C3C7B865097DF8CC0B37` | MATCH |

Compact recursive-manifest checks also match for Master-R8 (`40` files),
Candidate-C6 (`41`), Master-R7 (`39`), Candidate-C5 (`40`), and the K0
strategy/theory/validation trees (`10/8/6`).  Protected-tree drift is `0`.

No protected C5/C6, R7/R8, K0, proof, figure, bibliography, or historical ZIP
was changed.  No H2 archive was opened, listed internally, extracted, copied,
or used.

