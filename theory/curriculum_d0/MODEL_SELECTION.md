# Common native model selection

Status: **FROZEN before formulation derivation**  
Freeze time: `2026-08-12T13:19:41.3034409+08:00`

## Alternatives considered

| Choice | Source nativeness | Exact finite analysis | Fatal issue |
|---|---|---|---|
| Logistic classification | strong implicit-bias literature | rational iterates are lost to exponentials | terminal margin needs an asymptotic bridge and would make exact probes weaker |
| Square-loss, fixed output weights | common in shallow-ReLU theory | branch maps are affine in each hidden neuron | too close to R6-P04 and switched-affine algebra |
| Square-loss, both layers and bias trained | AGF and Tinaz et al. explicitly train both layers; Vardi et al. shows bias is substantive | rational inputs/parameters remain rational for finitely many steps; within-cell maps are polynomial | selected |
| Population gradient flow | strong alignment literature | exact only for special distributions | removes the sample-order/curriculum interface |

## Selected envelope

For rational data $D=((x_i,y_i))_{i=1}^n$ with $x_i\in\mathbb Q^d$ and
$y_i\in\mathbb Q$, use

\[
 f_\theta(x)=\sum_{j=1}^m a_j[\langle w_j,x\rangle+b_j]_+,
 \qquad \ell_i(\theta)=\tfrac12(f_\theta(x_i)-y_i)^2.
\]

All $a_j,w_j,b_j$ are trained simultaneously by exact per-example SGD with a
fixed rational step size $\eta>0$.  A curriculum is a finite word in sample
indices.  Compared curricula contain the same multiset in every compared epoch;
one fixed permutation may be repeated or two predeclared permutations may be
used.  ReLU has derivative $0$ at preactivation zero.

The main analytic envelope is $d\in\{1,2\}$, $m\in\{1,2,3\}$,
$n\in\{2,3,4\}$, one or two epochs.  These bounds define the probes, not an
aspirational theorem's final dimensional scope.

## Why this is native and different

- Both-layer training is used in contemporary feature-learning theory and is
  the smallest architecture in which the output residual couples neurons.
- Bias creates genuine positive-measure dead regions and must not be silently
  discarded; zero bias remains a covered boundary case.
- Exact finite rational trajectories permit proof auditing without calling a
  grid exact.
- Unlike R6-P04, this envelope has trainable output weights, trainable bias,
  widths one through three, open initialization regions, and multiple epochs.
  It does not add diversity to repair the old width lift, and it does not alter
  R6's frozen theorem or witness.

No post-result change of network, loss, zero convention, optimizer, parameter
training rule, or curriculum semantics is permitted.

