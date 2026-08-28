# Sampler-to-decision certificate

## The complete source certificate

For reference, the source PARTITION reduction satisfies all ten gates:

1. `p=Unif({+-1}^d)`, `A=-(d+5)ww^T`, and `C=sqrt(d)` have polynomial binary
   descriptions.
2. The base score is the explicit coordinatewise tanh formula.
3. The tilted law is a finite, positive Gibbs distribution.
4. On YES instances, the verifiable event
   `E={x:w^T sign(x)=0}` has target mass at least `200/201` after rounding.
5. On NO instances, `E` is empty for every rounded vector, so acceptance
   probability is zero.
6. The separation from a solution cube vertex to the complement of its sign
   cell is exactly one; hence `nu(E)>=q(E)-W_2(q,nu)^2`.
7. Rounding and the integer dot product are polynomial-time in the input bits.
8. One call succeeds with probability above `0.9` in YES and exactly one in NO.
9. `d,C,1/epsilon` are polynomial, but `||A||` is not.
10. The resulting implication is valid only against a runtime with no
    `poly(||A||)` charge (and, in a Turing statement, after specifying oracle
    precision/robustness).

## Why NORMGAP-K0 has no positive certificate

- G1 keeps the event/margin certificate but bounded weights make the target
  distribution pseudo-polynomially sampleable.
- G2-C1/C2 fall to the same projection DP; C3 fails score simulation before a
  target gap exists.
- G3 is not a sampler-to-decision NP reduction and its frozen oracle family is
  distinguishable at polynomial precision.

Therefore no new family satisfies all ten gates simultaneously.  In
particular, the source certificate cannot be relabeled as polynomial-norm
hardness merely because the matrix has a polynomial-length encoding.

