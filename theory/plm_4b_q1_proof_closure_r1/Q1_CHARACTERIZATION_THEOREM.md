# Q1 Four-Budget Characterization — Certification Target

Status: `ASPIRATIONAL TARGET; NOT CERTIFIED IN R1`.

For the frozen Q1 object and `q=n^{-1/2}`, the target is

`R_n^pair(a,s,b,t) asy q+(a+s^2)(b+t^2)+(s wedge t)^2+t(a wedge t)+s(b wedge s)`.

The constants must be positive and finite uniformly over all admissible M1
pairs, laws, sample sizes and budget cells, with dependence only on the fixed
regularity tuple `(B0,v_-,v_+,c_rad)`.  The upper decision rule is allowed to
depend on its fixed public pair.  The lower components may use different
fixed pairs because the pair supremum is outermost.

## Well-definedness verdict

For every nonempty fixed `P(Gamma)`, bounded clipping makes the risk finite;
M1 supplies at least one Borel constant rule, so the infimum is over a
nonempty set.  The outer supremum is an extended-real number and is finite by
the envelope.  No joint selector across pairs is used.  Per-pair learners may
use the public enumeration but not `P`, either nuisance truth, a near-best
population witness, or a realized risk.

The literal parameter declaration also permits variance tuples with
`v_->B0^2`.  Since `|u|<=B0` implies `E u^2<=B0^2`, every associated law
family is empty.  A nontrivial global lower theorem therefore needs an
explicit nonemptiness convention or compatible fixed tuple.  R1 records this
scope defect but does not use it alone as a rate refutation.

## Certification result

The Q1 quantifier repair is valid.  The matching numeric law is not certified:
several upper implications and the arbitrary-interval lower embeddings remain
unproved.  See `RESULT.md`.

