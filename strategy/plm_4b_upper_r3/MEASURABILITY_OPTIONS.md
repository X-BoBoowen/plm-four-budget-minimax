# Frozen Measurability Options and Execution Choice

Freeze time: `2026-08-14T17:15:11.6196674+08:00`.

Status: `OPTIONS FROZEN; M1 SELECTED BEFORE MAIN PROOF; EQUIVALENCE UNPROVED`.

## M1 — pointwise measurable/separable representation

Each public class carries a fixed countable pointwise-dense subclass with
measurable evaluations. Initial approximate ERMs select the first enumerated
function within `tau_n` of the enumerated infimum. Suprema use the countable
difference subclass.

For O, choose measurably the first coordinate with maximal `|T_i|`, solve
that coordinate from `P_n(Ta)=1`, enumerate rational values for the remaining
coordinates, and select the first objective value within `tau_n` of the
infimum. If all `T_i=0`, use the registered zero fallback. For R, enumerate
`Q^n`. Lower semicontinuity makes these enumerations objective-dense.

This gives an ordinary Borel estimator without convexity, compactness,
smoothness, or star-shapedness. It may, however, exclude pathological
nonseparable set-valued classes.

## M2 — outer expectation/probability

Outer probability can state uniform empirical-process inequalities for a
nonmeasurable supremum. It does not make the selected function or final
estimator sample-measurable and therefore does not by itself witness the
ordinary minimax infimum over estimators.

## M3 — universally measurable selector

A universally measurable approximate selector is available when the action
space is standard Borel and the objective correspondence has an analytic
graph. Literal arbitrary set-valued classes are not supplied with such a
coding or graph. Adding it is an explicit structural condition, not a theorem
for arbitrary sets.

## Frozen execution choice

R3 uses M1 because it is the weakest option among the three that immediately
defines the required ordinary estimator with a constructive tolerance. The
main proof must use `tau_n=n^-12` exactly.

## Terminal gate

Terminal A additionally requires a proof that replacing each literal public
class by its frozen M1 representation leaves every empirical infimum,
supremum, approximation budget, all-radii complexity and outer minimax class
unchanged. If that equivalence cannot be proved for arbitrary set-valued
classes, but all analytic O/R bounds pass under M1, Terminal B is mandatory.
Outer-expectation notation cannot erase this gap.

## Amendment M-001 — continuity justification (2026-08-14T17:22:36.0107642+08:00)

Reason: during the post-freeze M1 proof draft, the sentence “lower
semicontinuity makes these enumerations objective-dense” was found to be too
weak as a general mathematical statement. The registered objectives here are
stronger: bounded difference classes make each adversarial supremum finite;
it is convex in the finite-dimensional decision variable, hence continuous
on `R^n` (R) or on the normalization hyperplane (O). Therefore the frozen
rational parameterizations are objective-dense. The joint initial ERM also
enumerates `Q intersect [-3,3]` for the scalar coefficient together with the
frozen countable function representation.

Observation disclosure: O/R and measurable-interface proof drafts had been
written; no review or terminal had been selected. This amendment changes no
interface, class restriction, tolerance, constant, branch, gate or terminal
and cannot rescue a failed equivalence gate.
