# JDP-ADV-LB-K0 Candidate Lower Lemma

Label: `ASPIRATIONAL / UNPROVED / NOT NOVELTY-AUDITED`

Final status: `FORMALLY FALSE ON THE EXACT FAMILY`

## 1. Frozen statement

Let `c_0=2^-12`. The preregistered claim was:

> For every legal `d,T,epsilon,delta` and every causal future-only
> `(epsilon,delta)`-JDP learner, there exists an exact-family member `(U,v)`
> such that
> `E[R_T]>=c_0 min{T,d^(3/4)sqrt(T/epsilon)}`.

The order is

`forall legal parameters -> forall learners -> exists (U,v)`.

In the frozen regime `T epsilon>=d^(5/2)`,

`d^(3/4)sqrt(T/epsilon)/T=d^(3/4)/sqrt(T epsilon)<=1/sqrt(d)`,

so the minimum is the second branch.

## 2. What would have been required

The only admissible positive bridge was a direct contraction from one changed
record to the future expert/action transcript, then to weighted sign error.
The claim was about total regret, not an additive privacy penalty.

## 3. Decisive falsification

`PHASE_PRIVATE_FALSIFIER.md` constructs, on the allowed sequence

`d=4k`, `T=2^d`, `epsilon=1`, `delta=1/(100T)`,

a legal future-only JDP learner whose worst-member regret is

`o(d^(3/4)sqrt(T))`.

Because the candidate quantifies over every allowed positive `delta`, a single
allowed infinite sequence is enough. For every universal constant `c_0>0`,
the private upper is eventually below `c_0 d^(3/4)sqrt(T)`. This is a theorem
contradiction, not a search non-hit or finite-grid observation.

No inference is made about other hard families, pure-DP-only claims, adaptive
contexts, or a differently scaled parameter code.

