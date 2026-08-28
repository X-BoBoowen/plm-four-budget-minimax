# CA-F03-K0 Validation Results

## Test result

The final pre-audit suite has `10/10` passing tests. Tests were observed to
fail before both the recurrence and locator APIs were implemented. The
bundled-Python `mpmath` absence was diagnosed and replaced with a standard-
library Decimal backend; no package was downloaded.

## Locator result — noncertifying

At 100 decimal digits, the pre-registered points first entered
`|x|<=pi/4` at:

| `kappa` | first hit `t` |
|---:|---:|
| 10 | 223,969 |
| 16 | 555,078 |
| 32 | 1,996,882 |
| 64 | 7,215,125 |

These runs are labeled `FLOATING_LOCATOR`. They neither prove C-P nor refute
C-N. Effective locator runtime was about 11.2 minutes; retries and diagnostic
runs keep the total far below the two-hour budget.

## Exact certificate result

The analytic phase proof establishes, independently of locators,

```text
tau_kappa<=ceil(2^18(1+kappa)^2)<T_kappa
```

for every real `kappa>=10`. The proof uses exact family algebra, normalized
EMA weights, an `O(kappa)` initial-memory burn-in, fixed 3000-step dyadic
adaptation windows, and a uniform `q_t>1/4` active-phase direction bound.

## Resource and artifact audit

- symbolic/analytic implementation: one shared module, below 500 nonblank
  lines;
- interval implementation: not needed and not created;
- recurrence representation: one scaled representation, with raw recurrence
  only as an eight-step test cross-check;
- locator points: exactly four;
- broad grid and new web retrieval: zero;
- schedule/family modifications: zero.

## Validation disposition

`EXTREMAL FAMILY HAS POLYNOMIAL HITTING TIME — LOCAL MECHANISM SIGNAL ONLY`

