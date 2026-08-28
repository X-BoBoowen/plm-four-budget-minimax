# Exact finite enumeration

The code uses only integer bit vectors and exhaustive subset/trace enumeration.

| k | N | observed cardinality | formula | observed VC | theorem |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 2 | 2 | 1 | 1 |
| 1 | 2 | 3 | 3 | 1 | 1 |
| 1 | 3 | 4 | 4 | 1 | 1 |
| 1 | 4 | 5 | 5 | 1 | 1 |
| 2 | 1 | 4 | 4 | 2 | 2 |
| 2 | 2 | 9 | 9 | 2 | 2 |
| 2 | 3 | 16 | 16 | 2 | 2 |
| 2 | 4 | 25 | 25 | 2 | 2 |
| 3 | 1 | 8 | 8 | 3 | 3 |
| 3 | 2 | 27 | 27 | 3 | 3 |
| 3 | 3 | 64 | 64 | 3 | 3 |
| 3 | 4 | 125 | 125 | 3 | 3 |

All residuals are zero. No floating point, optimization solver, timeout, or
search non-hit is involved.

