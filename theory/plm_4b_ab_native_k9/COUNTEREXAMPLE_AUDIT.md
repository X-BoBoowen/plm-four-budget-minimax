# Counterexample and Falsifier Audit

## Independent raw-law reconstruction

The hostile implementation independently rebuilt the six atoms from the
treatment probabilities and Bernoulli outcome conditionals; it did not import
the production verifier.  Exact rational fixtures checked normalization,
strict positivity, exact treatment mean and variance, PLM moments, common
reference, target separation, budgets, envelopes, and the public interface.

Central, `a=0`, `b=0`, `(a,b)=(1,1)`, `n=1,15,16`,
`v0=10^-6`, and `v0=(2999/1000)^2` with `B0=3` passed.  The last two are
rational approaches to the two open variance boundaries; they do not claim a
closed-boundary theorem.

## Deliberate corruptions

- doubling `Delta` broke moment matching, target separation, and the common
  reference and was rejected;
- removing the `Delta eta` correction from `kappa` broke moment matching and
  was rejected by the main verifier;
- exposing `phi_1` or a label token in a public singleton was rejected.

These mutation checks show that the audits can fail for the fatal errors they
are meant to detect.

## Low-order distinguisher attack

For each label, averaging the original raw law over latent sign gives the
same six-atom vector `Q`; because `X` is uniform and the sign prior is
symmetric, the complete one-observation mixture law is identical across
labels.  Thus no one-observation statistic, including conditional first or
second moments, distinguishes them.

Across observations the latent coordinate/sign is shared, so dependencies do
remain.  They are not assumed away: their complete second-moment signature is
the same/opposite/off-coordinate Gram matrix, and the exact finite-mixture
chi-square calculation controls all likelihood information, not merely a
chosen low-order statistic.

No valid counterexample was found.  This non-hit receives no theorem credit;
the analytic channel/reference/Gram/testing certificates carry the proof.
