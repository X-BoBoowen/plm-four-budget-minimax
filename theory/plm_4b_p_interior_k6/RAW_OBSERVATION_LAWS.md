# Complete Raw Observation Laws

Suppress the fixed covariate value `x` and write `z=z(x)`. For
`t in {-L,0,L}` define

| `t` | `a_t` | `b_t` |
|---:|---:|---:|
| `-L` | `(v0+eta^2)/(2L^2)` | `-eta/(2L)` |
| `0` | `1-(v0+eta^2)/L^2` | `0` |
| `L` | `(v0+eta^2)/(2L^2)` | `eta/(2L)` |

Equivalently, `b_t=eta t/(2L^2)` on all three atoms. Then

```text
p_t(z eta)=a_t+z b_t,
p_t(-z eta)=a_t-z b_t.
```

For each of the six pairs `(t,r)`, `r in {-1,+1}`, the complete masses are

```text
P_0,z(t,r)=1/2 (a_t+z b_t)(1+r z gamma/A),
P_1,z(t,r)=1/2 (a_t-z b_t)(1+r(Delta t+z kappa)/A).
```

There are no omitted observation atoms.

## Atomwise positivity

The treatment factors are strictly positive by the three-point certificate.
The outcome factors are strictly positive because
`gamma<A` and `Delta L+kappa<A`. Thus both labels and signs have the same six
observation atoms and no mass is negative.

## Normalization

For fixed `t`, summing over `r` removes the outcome factor and returns the
treatment mass. Summing over `t` then gives one. This proves normalization
separately for `P_0,+`, `P_0,-`, `P_1,+`, and `P_1,-` without using mixture
closeness.

## No observation-space mismatch

All four raw components use the common space

```text
X in {0,1}^d, T in {-L,0,L}, R in {-1,+1}.
```

Because every raw atom is positive, subsequent likelihood ratios have no
zero-reference convention.

