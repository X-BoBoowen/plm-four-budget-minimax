# Certified positive-risk periodic family

## Base object

Use inputs `(-1,0,1)`, labels `(-1,2,1)`, `eta=1/4`, order `ACB`, and two
epochs.  The rational interval box and Krawczyk computation in
`validation/symcurr_k1/outputs/INTERVAL_CERTIFICATE.md` prove a unique base
periodic point `q_*` in the displayed box with strict itinerary `111011`.

The empirical risk at `q_*` lies in

\[
[0.4783470563178821,0.4784066590735481],
\]

so it is strictly positive.  Interval Schur recursion proves the base/tangent
return is strictly contracting.

## Exact lift

For every `c_1,c_2>0` with `c_1^2+c_2^2=2`, exact invariance gives the same
base update and hence the period-two-epoch orbit

\[
(c_1q_*,c_2q_*)\mapsto(c_1q_*,c_2q_*)
\]

under the full return map.  The family is one-dimensional, and all its members
have the same represented function and positive empirical risk.

At the symmetric member `c_1=c_2=1`, the quotient quadratic has certified
Schur margins at least `0.4432899380185321` and
`0.004248764624644091`; the tangent unit is simple and semisimple.

## Exact scope of the certificate

Certified:

1. a unique strict base-cycle root in the box;
2. positive risk;
3. exact positive-proportional periodic-family lift;
4. base contraction;
5. quotient-normal contraction and no unit Jordan chain at the symmetric
   member.

Not certified:

1. uniform normal contraction for an interval of ratio leaves;
2. domination and nonlinear remainder bounds in full parameter space;
3. a forward-invariant open tube or positive-volume basin;
4. any paired native gate-specialization conclusion.

The result is therefore a certified periodic-family object, not a certified
normally attracting family.

