# SYMCURR-K0 definitions

## Native sample and epoch maps

Write `h_j=(w_j,b_j)` and `u_i=(x_i,1)`.  For sample `i`, define

\[
z_{ij}=h_j^\top u_i,\quad g_{ij}=\mathbf 1\{z_{ij}>0\},\quad
r_i(\theta)=\sum_j a_j g_{ij}z_{ij}-y_i.
\]

With `ReLU'(0)=0`, the exact sample map `F_i` is

\[
a_j^+=a_j-\eta r_i g_{ij}z_{ij},\qquad
h_j^+=h_j-\eta r_i a_jg_{ij}u_i.
\]

For word `C=(i_1,...,i_n)`, updates occur left to right and

\[
E_C=F_{i_n}\circ\cdots\circ F_{i_1}.
\]

The infinite periodic curriculum is iteration of `E_C` with a fixed forcing
phase.  A within-epoch orbit is strict-gate if every `z_ij` at every visit is
nonzero; only there is the displayed classical Jacobian used.

## Symmetry and function-level specialization

The identical-neuron manifold is

\[
\mathcal S=\{(a_j,h_j)=(a,h)\text{ for all }j\}.
\]

For parameter `theta`, neuron `j` has dataset prediction vector

\[
v_j(\theta)=(a_j[z_{1j}]_+,\ldots,a_j[z_{nj}]_+)\in\mathbb R^n.
\]

A region is functionally specialized only if at least two nonzero `v_j` are
not proportional and this property is invariant under permuting neurons.
Merely leaving `S`, changing parameter labels, or rescaling a neuron is not
specialization.

## Stability notions

- **Full local attraction:** every eigenvalue of the full epoch derivative is
  strictly inside the unit disk, or an explicit center/quotient argument plus a
  contracting normal bundle is supplied.
- **Transverse instability:** the standard-representation block has an
  eigenvalue outside the unit disk.  This alone says nothing about the tangent
  orbit, basin, or terminal function.
- **Open basin certificate:** an explicit open set with a gate-itinerary
  invariant bound and a contraction/forward-invariance proof.
- **Natural probability:** volume of that open set divided by the frozen
  `[-4,4]^{m(d+2)}` box, accounting for all neuron permutations if applicable.

## Matched control

For a certified native orbit, freeze the complete gate itinerary and apply the
same sample order, data, step size, and initialization to the resulting smooth
polynomial maps.  A native feature-learning separation must change the
collapse/specialization classification relative to this control, rather than
merely change an ordered Jacobian product.

