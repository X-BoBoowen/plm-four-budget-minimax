# Complete symmetry decomposition

**Evidence: EXACT PROOF on every strict-gate symmetric base orbit.**

## Exact invariance

If all `(a_j,h_j)` are equal, every neuron has the same preactivation, gate,
and update under each sample.  Equality is preserved sample by sample, hence
`S` is invariant for every finite or periodic curriculum.

On an active symmetric visit write `z=h^T u`, `r=m a z-y`.  The induced base
update is

\[
a^+=a-\eta rz,\qquad h^+=h-\eta ra u.
\]

## Full one-sample derivative

For arbitrary perturbations,

\[
\delta r=\sum_k(z\,\delta a_k+a u^\top\delta h_k).
\]

Permutation equivariance decomposes parameter space into one trivial/common
mode and `m-1` copies of the standard/zero-sum mode.

For a common perturbation `(alpha,v)`, the tangent block is

\[
T_i=\begin{pmatrix}
1-\eta m z^2&-\eta(m a z+r)u^\top\\
-\eta(m a z+r)u&I-\eta m a^2uu^\top
\end{pmatrix}.
\]

For each zero-sum perturbation, `delta r=0` and the transverse block is

\[
M_i=\begin{pmatrix}
1&-\eta r u^\top\\
-\eta r u&I
\end{pmatrix}.
\]

At an inactive visit both blocks are identities.  At gate equality the native
map is not classically differentiable across the guard, so neither formula is
used as a two-sided Jacobian.

## Epoch derivative and stability

Along a strict symmetric within-epoch orbit, respecting the evolving base
state,

\[
T_C=T_{i_n}(q_{n-1})\cdots T_{i_1}(q_0),\qquad
M_C=M_{i_n}(q_{n-1})\cdots M_{i_1}(q_0).
\]

The full epoch derivative is similar to

\[
T_C\oplus\underbrace{M_C\oplus\cdots\oplus M_C}_{m-1},
\]

so full local attraction requires both `rho(T_C)<1` and `rho(M_C)<1`, except
where a separately proved quotient/center argument applies.  `rho(M_C)>1`
only proves transverse linear instability.

## Neutral-direction audit

If a vector `v` is orthogonal to every augmented input active along the orbit,
then `(0,v)` is fixed by every relevant tangent and transverse factor, giving
an exact eigenvalue one.  Strict parameter-space attraction is impossible
unless the active augmented inputs span `R^{d+1}` or this direction is handled
by an explicit quotient/center theorem.

At a zero-residual symmetric fixed point, positive homogeneity gives the
scaling direction `(-a,h)`.  Substitution into `T_i` yields eigenvalue one for
every sample.  Therefore a zero-risk point cannot be claimed as an isolated
strict parameter attractor; a specialization conclusion must use a
function-space/manifold argument.  No such neutral direction is silently
discarded in K0.

