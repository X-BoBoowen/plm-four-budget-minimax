# Frozen Sole Falsifier

Freeze time: `2026-08-23T21:05:35.0376517+08:00`.

The single hostile falsifier is an independently coded raw-law audit.  It
must not import the production verifier's identity routines or compute its
expected values from those routines.

It will:

1. generate all six `(tau,r)` masses from the original treatment and outcome
   conditionals for both labels and both latent signs;
2. independently check normalization, strict positivity, treatment mean,
   exact equal residual variance, PLM conditional means, the sign-averaged
   reference, and exact target separation;
3. audit `a=0`, `b=0`, `(a,b)=(1,1)`, `n=1,15,16`, and approach to
   `v_->0` and `v_->B0^2` without replacing strict interior by a uniform
   margin;
4. verify that `G_mu=G_pi={0}` is public and label-blind and that the finite
   latent Walsh dictionary appears only in the adversary's law family, not in
   either public class or learner input;
5. search for one- and low-order distinguishing statistics; in particular it
   must verify equality of the one-observation sign mixtures and report the
   first multi-observation discrepancy controlled by the Gram calculation;
6. use symbolic algebra and exact rational fixtures where possible and
   high-precision diagnostics only as explicitly heuristic boundary evidence.

The falsifier may kill the route.  A non-hit cannot prove the theorem.
