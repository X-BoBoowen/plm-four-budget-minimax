# Common definitions

Status: **FROZEN with `MODEL_SELECTION.md`**.

Let $z_{ji}(\theta)=\langle w_j,x_i\rangle+b_j$,
$g_{ji}(\theta)=\mathbf 1\{z_{ji}(\theta)>0\}$, and
$r_i(\theta)=\sum_j a_jg_{ji}(\theta)z_{ji}(\theta)-y_i$.
The exact simultaneous sample map $U_i$ is

\[
\begin{aligned}
a_j^+&=a_j-\eta r_i g_{ji}z_{ji},\\
w_j^+&=w_j-\eta r_i a_jg_{ji}x_i,\\
b_j^+&=b_j-\eta r_i a_jg_{ji}.
\end{aligned}
\]

All right-hand quantities are evaluated at the pre-update parameter.  The
curriculum map for $c=(i_1,\ldots,i_T)$ is
$U_c=U_{i_T}\circ\cdots\circ U_{i_1}$.

## Native objects

- **Activation matrix:** $G(\theta)=(g_{ji}(\theta))_{j,i}$.
- **Itinerary:** $(G(\theta_t))_{t=0}^T$ under a specified curriculum.
- **Gate event:** a triple $(t,j,i)$ for which the strict sign of
  $z_{ji}$ differs between $\theta_t$ and $\theta_{t+1}$; equality is recorded
  separately and never called a crossing.
- **Fixed-cell extension:** for a binary gate matrix $G$, $P_i^G$ is the
  polynomial map obtained from $U_i$ by replacing every gate indicator with the
  corresponding constant in $G$, without asserting that its image stays in the
  cell.
- **Functional representation:** the vector
  $\Phi_D(\theta)=(f_\theta(x_1),\ldots,f_\theta(x_n))$ together with the
  realized activation matrix.  Parameter permutations alone do not constitute
  a representation difference.
- **Terminal empirical risk:**
  $L_D(\theta)=n^{-1}\sum_i\ell_i(\theta)$.
- **Initialization region:** a rational polyhedron or basic semialgebraic set in
  parameter space.  A positive-measure claim requires a nonempty open subset or
  a certified full-dimensional rational box.
- **Finite prefix reach set:** for region $R$ and word $c_{1:t}$,
  $\mathcal R_t=U_{c_{1:t}}(R)$.  A symbolic over/under-approximation is labeled
  as such; a finite grid is never equated with $\mathcal R_t$.
- **Permutation symmetry:** $S_m$ acts by simultaneously permuting
  $(a_j,w_j,b_j)$.  The identical-neuron diagonal is its fixed subspace.

## Evidence conventions

`EXACT PROOF` is symbolic and quantified; `CERTIFIED FINITE` is an exhaustive
finite statement with a proved finite domain; `HEURISTIC` includes simulations
and sampled boxes; `NON-HIT — ZERO EVIDENCE` is a failed search.  Fraction
arithmetic certifies a displayed finite trajectory only, not a continuum.

