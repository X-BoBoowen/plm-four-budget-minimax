# Public Selector, Fallback, and Borel Implementation

For each fixed M1 pair, empirical objectives are countable suprema of Borel
functions.  Initial fits select the first enumerated candidate within a fixed
`tau_n` of the countable infimum.  Finite-dimensional edit variables are
enumerated over rational vectors; continuity of each finite objective and
coercive truncation make rational candidates objective-dense.  First-within-
tolerance selection, deterministic public-budget routing, denominator
truncation and final clipping are Borel.  This proves U24 per pair and does
not assert a jointly Borel map in `Gamma`.

The selector uses only `x=a+s`, `y=b+t`, fixed constants and the sample.  It
never compares unknown risks or realized nuisance errors.  The deterministic
algebra `min(T_mu,T_pi) asy X` and the safe/unsafe budget partition remain
valid, including zero faces and `n=1` clipping.

However, the risk statement for the selected branch assumes the unresolved
O/R oracle tails.  Fallback algebra cannot manufacture those antecedents.
Hence U23 is `UNRESOLVED` although its measurability and public-input portions
are proved.

