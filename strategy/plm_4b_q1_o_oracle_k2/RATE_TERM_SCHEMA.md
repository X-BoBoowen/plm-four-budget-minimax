# Frozen O Rate-Term Schema

Freeze time: `2026-08-23T16:28:23.0110761+08:00`.

Status: `LINE-COMPLETE ACCOUNTING TEMPLATE / NO ABSORPTION YET`.

For `1<=z<=c n`, write

\[
r=\bar s,\quad d=d_\pi,\quad w_z=\sqrt{z/n},\quad
\ell=\sqrt{\tau_n/\lambda_O}.
\]

The all-`z` proof must display a deterministic part `R_0^O` and a confidence
part `R_z^O` before any simplification.  At minimum the ledger must retain
separate occurrences of

\[
ad,\quad x^2,\quad r^2,\quad \lambda_Od^2,\quad \tau_n,
\quad \ell(a+r),
\]

and

\[
(1+a+d+x+r)w_z,\quad {ad\over r}w_z,
\quad \left(1+{d\over r}\right)w_z^2,
\quad w_z^3,\quad \ell w_z.
\]

The final term ledger must additionally identify, without double counting:
the influence average, weighted-noise edit, approximation influence,
approximation-weight edit, fitted-difference calibration, fitted-denominator
perturbation, approximate-minimizer tolerance, denominator event,
normalization-hyperplane event, fallback, and clipping.

Required integrated danger checks are

\[
ad\lesssim q+ay+x^2,
\qquad {ad\over r\sqrt n}\lesssim q+ay+x^2,
\qquad {d\over nr}\lesssim q.
\]

No term may be deleted because it is bounded; each must have an explicit
destination.

