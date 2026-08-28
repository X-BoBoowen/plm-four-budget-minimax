# CB-F03-PD2 Shared-Mechanism Dependency Graph

## Frozen mechanism chain

```text
multidimensional gradient rotation
        |
        v
EMA/current-gradient mismatch
        |
        |  R_t = eta_t[<g_t,D_t^{-1}(g_t-mhat_t)>]_+
        v
coordinatewise normalized direction D_t^{-1}mhat_t
        |
        +------------------------------+
        |                              |
        v                              v
positive absorption              persistent rotation debt
inside one energy bridge         in one frozen 2-D family
        |                              |
        v                              v
polynomial telescope             invariant trap/cycle or
to T_F03                         recovery time > T_F03
        |                              |
        v                              v
full-class stationarity          same-class counterexample
```

## Structural precursor branch

```text
native a.e. Hessian-growth law
        |
normalized negative-gradient curve
        |
candidate exponential (GG-d)
        |
        +--> only an exponential pointwise cap
             (not polynomial EMA control)
```

`(GG-d)` is upstream context, not the central shared quantity. If it becomes
an independent nonstandard theorem, PD2 has two positive breakthroughs and
fails. If it is routine, the EMA/rotation debt remains unresolved.

## Exact positive dependency

```text
(GG-d) or equivalent line-segment control
        + frozen EMA identities
        + changes in Psi_t and U_t
        + first-stage raw-scale reserve
        |
        v
(CB-d)
        |
        v
nonnegative energy telescope
        |
        v
polynomial initial budget + stationarity coercivity
        |
        v
immutable T_F03
```

The last arrow fails the design audit: the frozen raw-scale reserve makes the
initial budget exponential, while removing it reopens the first-step debt.
A burn-in or coercivity theorem would be a separate arrow and hence a second
breakthrough.

## Exact negative dependency

```text
curved clipped-tangent valley legality
        |
trajectory-level large rotation above epsilon
        |
sustained R_t and wrong normalized direction
        |
finite invariant / return map / recovery inequality
        |
||grad f_t||>epsilon for all t<=T_F03
```

The frozen family passes the static legality arrow but the design supplies no
bounded certificate for the next two arrows. Static angle variation is not a
trajectory trap.

## Independence diagnosis

The missing positive early-transient/coercivity theorem and the missing
negative full-horizon invariant are not two formulations of the same
statement. Both involve `R_t`, but one must upper-control it for every legal
history while the other must construct and certify a persistent orbit in one
specific family. Their conclusions, quantifiers, and mathematical objects
differ. The single-shared-bridge requirement therefore fails.

