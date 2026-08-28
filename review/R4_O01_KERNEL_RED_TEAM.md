> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# R4-O01 Kernel Reviewer-2 Audit

## Hostile review questions

1. **Is the positive lower bound quantified into impossibility?**  Not proved.
   The universal sublog schedule is much stronger than fixed-bit instability.
   It can still be compatible with a hyperbolic escape whose time is
   `2^(Theta(M))`, because that is `T^o(1)` under `M=o(log T)`.  The kernel did
   not construct the required escape.

2. **Is the negative stability result only a subclass result?**  Yes.  It
   assumes compact common trajectories, uniform drift closeness, strong
   monotonicity and summable cycle errors.  Polynomial stationarity of one
   full-precision trajectory does not imply those assumptions.  It cannot kill
   the existential claim.

3. **Was an excluded numerical mechanism used?**  No.  `epsilon` stays positive,
   exponent range is unbounded, ties-to-even and binade carry are explicit, and
   no underflow, overflow, clipping, stochastic rounding or master-weight
   rounding appears.

4. **Does the cyclic dataset encode a rounding threshold?**  The frozen grammar
   creates that risk.  Its finite odd-denominator residue structure is designed
   to make all mantissa phases auditable, but no member was selected and no
   threshold-tuned witness was claimed.  A future hand-picked member would
   still need the full same-instance and all-residue certificates.

5. **Does `epsilon` eventually dominate?**  It does in the interpolating/stable
   regimes and is central to the partial falsifier.  It need not protect a
   noninterpolating cyclic cancellation with a nonzero limiting second moment.
   The kernel did not resolve that dangerous regime.

6. **Does the `1/t` schedule erase persistent error?**  It erases a robust
   vanishing drift bias through the diagonal stability argument.  Near an
   unstable harmonic drift, however, the product of `(1+gamma/t)` grows
   polynomially and can amplify `2^-M` forcing.  No exact recurrence proved
   which regime the frozen class realizes.

7. **Was `M=o(log T)` misunderstood?**  No.  Constant `M`, slowly diverging
   schedules and the requirement that one precision is used throughout each
   run were kept separate.  The construction was denied credit because it did
   not handle every schedule.

8. **Would a low-dimensional success be only a numerical-analysis note?**
   That risk remains.  The kernel status confers no paper-floor credit.  Even a
   correct two-dimensional escape would require the post-signal audit to decide
   whether it changes optimizer-state theory broadly enough.

9. **Do the closest works already contain the core insight?**  Tang--Li--Zou
   contain the sufficient precision sensitivity; Gupta et al. contain the
   denominator-driven local distortion.  The only unoccupied insight would be
   the uniform long-horizon separatrix or its all-class impossibility.  The
   kernel certified neither.

10. **Does the current evidence change the next research decision?**  Yes, but
    only negatively at the allocation level: stable subclasses are no longer a
    plausible positive mechanism, while the sole surviving separatrix program
    requires several simultaneous exact identities and all-residue control.
    Under the fixed cap there is no evidence warranting post-signal investment.

## Strongest rejection

> The project has derived a correct floating-point envelope and a conditional
> perturbation lemma, but the proposed theorem concerns an adversarially
> unstable cyclic orbit.  Neither compact stability nor one-step distortion
> decides that orbit, and the construction record lacks an instance, an
> invariant, a uniform mantissa forcing and an `S_T` lower bound.  Calling this
> a signal would turn a proof obligation into a result.

## Reviewer disposition

Downgrade/retain as:

`KERNEL INCONCLUSIVE — PARK WITHOUT CREDIT`.

Reviewer 2 authorizes no new grammar, route or replacement candidate.
