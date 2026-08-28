# Same-pair lower assembly

Let

`R(Gamma*)=inf_delta sup_{P in P(Gamma*)} E_P|delta−beta(P)|`.

The arbitrary-estimator certificate gives, for every rule and every component subfamily,

`sup_{P in P_i*} E_P|delta−beta(P)| >= c_(i,rho) x_i`,

where `x_i` is q, P, O, ab, or M after the all-n splice. Since every `P_i*` is a subset of the same `P(Gamma*)`, taking the infimum only after all five inequalities gives

`R(Gamma*) >= max{c_q q,c_P P,c_O O,c_ab ab,c_M M}`.

This maximum is now inside one pair. No outer public-pair supremum is used to change experiments.

## Small branches

The common q subfamily yields:

- P: if `s^2<q`, then `P=s(b∧s)<=s^2<q`; if `n<16`, `P<=1<=4q`;
- O: the exact mirror;
- ab: if `a^2+b^2<q`, then `ab<q/2`; if `n<16`, `ab<=1<=4q`;
- M: if `(s∧t)^2<q`, then `M<q`; if `n<16`, `M<=1<=4q`.

Zero terms are trivial. Equality belongs to the large branch by the frozen predicates. Therefore all splices occur without changing `Gamma*`.

Let `c*_rho` be the minimum of the positive large-branch component constants and the corresponding q-splice constants. It depends only on fixed `rho`; it is independent of `n,a,s,b,t,Gamma*,P`. Then

`R(Gamma*) >= c*_rho max{q,ab,M,O,P}`

`>= (c*_rho/5)(q+ab+M+O+P)`.

Candidate-C5's exact algebra `S0<=X<=2S0`, `S0=ab+M+O+P`, yields

`R(Gamma*) >= (c*_rho/10)(q+X)`.

Finally the original outer risk is at least `R(Gamma*)`, but the substantive strengthening has already occurred at the fixed-pair level.
