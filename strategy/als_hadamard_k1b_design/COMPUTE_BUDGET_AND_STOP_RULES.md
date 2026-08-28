# Future K1B compute budget and stop rules

**Status:** `PREREGISTERED DESIGN ONLY — COMPUTE IS NOT AUTHORIZED`.

## 1. Test-first rule

If and only if the PI separately authorizes execution, every implementation
must begin with tests that fail because the new implementation is absent.
Tests must cover a known fixed-manifold point, a deliberately Gram-singular or
out-of-domain point, exact-versus-high-precision agreement, all three
intermediate sequential Gram residuals, quotient invariance, retraction
residuals, update order, and every reported Taylor coefficient.

No source, symbolic enumerator, or trajectory may precede the failing-test
record.

## 2. Object cap

Future computation is capped at exactly the following possible objects:

1. one exact `b=4,L=4` symbolic Taylor audit of the frozen sweep and chosen
   quotient/retraction;
2. one `b=4` second-order normal-form certificate;
3. at most three computational perturbation classes: `F1+F2`, `F3+F4`, and
   `F5+F6` from the falsifier specification;
4. at most 36 high-precision trajectories total, at most 12 per class and at
   most 200 sweeps per trajectory, used only to seek a falsifier.

There is no grid over `b,L,r,k`, no K0/K1 rerun, no alternative fixed-point
search, and no parameter sweep after observing results.

## 3. Time cap

The total machine budget is 24 CPU-hours on CPU-only hardware:

- up to 8 CPU-hours for the exact Taylor audit;
- up to 8 CPU-hours for the second-order certificate;
- up to 6 CPU-hours for all high-precision falsifier trajectories;
- up to 2 CPU-hours for fresh tests and read-only report verification.

Wall-clock or solver failure does not transfer unused time to a new object.
The object cap controls even if the time cap is not exhausted.

## 4. Evidence columns

Every future report must separate:

| Column | Permitted content | Mathematical use |
|---|---|---|
| exact | rational/symbolic equality after justified finite reduction | proof or counterexample component |
| certified | interval/rational bound with error enclosure | proof or counterexample component within stated range |
| heuristic | high-precision/floating trajectory | falsifier lead only |

Automatic differentiation may cross-check an already derived expression but
cannot supply the theorem remainder bound. A symbolic expression without a
finite-reduction justification is not exact certification.

## 5. Stop rules

- A certified escape or other death evidence stops all positive-route work
  and triggers terminal 3.
- Loss of a legal quotient/retraction/tube definition stops before code and
  triggers terminal 2.
- Qualitative local stability without explicit polynomial constants triggers
  terminal 4.
- Exhausting the cap without a complete positive or negative certificate
  triggers terminal 5, with zero credit.
- Solver error, timeout, or perturbation non-hit is recorded as computational
  failure/non-evidence and cannot be interpreted as stability.
- A direct theorem-level collision, if separately authorized and certified in
  a future phase, triggers terminal 7. No search is authorized here.

## 6. Current effect

No test, source file, validation directory, output, or trajectory is created
in this design round. Because the design-stage recommendation is not to
execute K1B, this budget remains a counterfactual audit record rather than an
active allocation.

