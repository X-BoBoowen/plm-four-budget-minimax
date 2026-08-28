# Empty and saturation boundary theorem

## Empty stratum E

For the treatment residual \(u=T-\pi(X)\), the authoritative envelope gives \(|u|\le B_0\) almost surely. Therefore
\[
\mathbb E[u^2\mid X]\le B_0^2\quad\text{a.s.}
\]
If the model also requires \(\mathbb E[u^2\mid X]\ge v_->B_0^2\), the constraints are inconsistent. Every public law class is empty. We record nonexistence of an experiment rather than assigning a value through a formal convention for \(\sup\varnothing\).

## Saturation stratum S

If \(v_-=B_0^2\), the two inequalities force
\(\mathbb E[u^2\mid X]=B_0^2\) and \(u^2=B_0^2\) a.s. Conditional centering \(\mathbb E[u\mid X]=0\) then gives
\[
\Pr(u=B_0\mid X)=\Pr(u=-B_0\mid X)=1/2.
\]
Because \(|T|\le B_0\) and \(T=\pi(X)+u\), simultaneous feasibility of both conditional support points requires \(\pi(X)=0\). Thus \(T=u\), and the partially linear moment identity becomes
\[
\beta=\frac{\mathbb E[TY]}{\mathbb E[T^2]}
=\frac{\mathbb E[TY]}{B_0^2}.
\]

The clipped sample estimator
\(\widehat\beta=(2nB_0^2)^{-1}\sum_{i=1}^{2n}T_iY_i\), with the authoritative target clipping, is public and satisfies the K5 bound \(1/\sqrt{2n}\) for every nonempty public pair. A legal singleton public pair and two bounded outcome laws give the K5 two-point Le Cam lower \(3/(128\sqrt n)\). Both statements are expected-\(L_1\), all-\(n\), and independent of nuisance budgets.

This discontinuity is structural: variance slack permits hidden treatment-direction perturbations, whereas equality with the envelope removes the propensity nuisance. Interior lower constants may vanish as the slack closes, so no uniform continuity claim is made.

