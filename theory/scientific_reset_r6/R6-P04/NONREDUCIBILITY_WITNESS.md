# R6-P04 Frozen Nonreducibility Witness

## Pair

`I_1` and `I_2` use the same scalar ReLU, `w_0`, `eta`, `m` copies of `A=(1,-c)` and `n` copies of `B=(-1,1)`. Only order differs:

- `I_1=A^mB^n`;
- `I_2=B^nA^m`.

## Surrogate equality claims to certify

Because order is not an input to the static empirical risk, both instances share

`R(w)=[m ell(w;A)+n ell(w;B)]/(m+n)`

as a function, hence share all derivatives at every point where they exist. At `w_0>0`, in particular,

- `R(w_0)` matches;
- `R'(w_0)=m(w_0+c)/(m+n)` matches;
- `R''(w_0)=m/(m+n)` matches.

The update count and the multiset `{eta,...,eta}` also match.

## Native-behavior claim to certify

When A crosses the gate, B receives `n` active gradients in `I_1` but zero active gradients when it occurs before A in `I_2`. The exact terminal B-loss ratio target is `q^(2n)`.

## Legality audit

- source-native: single-pass curricula and activation order are documented in the S4 sources;
- natural: no hidden label, oracle or artificial information restriction is added;
- ML-specific: the zero/nonzero gradient is created by a ReLU parameter crossing under SGD;
- theorem-relevant: it is the proposed activation-access edge;
- field-level status: unresolved before execution because the scalar proof may be fully absorbed by R-F.

