# Multiplier and Product-Class Audit

## Localized empirical-process lemma

Let `H` be a countable class with envelope `B`, and assume
`R_n(r;H)<=c_rad r0 r` for every `r>=r0`.  Let `w` be either a fixed bounded
function of `X` or a bounded random multiplier with `E[w|X]=0`.  For
`d_z=C(r0 vee h_n)+sqrt(z/n)` and `1<=z<=cn`, conditional
symmetrization, the contraction inequality and Bernstein concentration for a
countable supremum give, with failure `C exp(-z)`, simultaneously for all
`f in H`,

`|(P_n-P)(wf)| <=K{d_z||f||2+d_z^2}`.  (M1)

For a conditionally centered `w`, `P(wf)=0`, so the same display bounds
`|P_n(wf)|`.  Applying contraction to `x -> x^2` on `[-B,B]` gives

`|(P_n-P)f^2| <=K{d_z||f||2+d_z^2}`.  (Q1)

To prove the all-function form, peel the deterministic L2 shells beginning
at `d_z`.  On shell `j`, allocate confidence `z+2j+log M`, where `M` is the
finite number of process families.  The expected supremum is at most
`K r0 2^j d_z`; the variance term is at most
`K 2^j d_z sqrt((z+2j)/n)`.  Since `d_z>=r0,sqrt(z/n),h_n`, and the envelope
makes the shell count at most `C log(e/d_z)`, the `j/n` remainder is bounded
by `K d_z^2`.  For `||f||<d_z`, use inclusion in the `d_z` ball, not function
rescaling.  Summing shell failures gives `K exp(-z)`.  This proof includes
`r0=0` and uses no star hull.

## Actual products

| Product | What varies after conditioning | Reduction | Extra class needed? |
|---|---|---|---|
| `xi f` | only `f`; `xi` bounded and centered | conditional contraction | no |
| `m0 f` | only `f`; `m0` fixed bounded | contraction for centered empirical process | no |
| `r_pi f` | only `f`; `r_pi` fixed proof comparator | contraction plus population Cauchy | no |
| `f^2` | one `f` | quadratic contraction | no |
| `(tilde m-m0)^2` | fitted function fixed after D2 | single-function Bernstein on D1 X | no |
| `(m0-hat m)f` | `hat m` is an unrestricted edited vector | controlled deterministically by `H_pi(hat m)`; no empirical supremum over `m` | no |
| `r_m(hat pi-g_pi)` | edited vector plus fitted index | U16 uniform calibration, then U17 substitution | no |
| `r_m r_pi` | edited vector plus fixed comparator error | empirical Cauchy--Schwarz | no |

There is no process in U15--U17 containing two simultaneously varying
function-class indices.  Thus individual M1 complexity is sufficient for the
actual proof.  Invoking a hypothetical product-class bound would be
unnecessary; no joint-product assumption is imported.

