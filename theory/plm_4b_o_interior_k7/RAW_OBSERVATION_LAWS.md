# Complete Raw Six-Atom Laws

Suppress `x` and write `z=z(x)`. For the frozen treatment mean `z gamma`,

| atom `u` | `a_u` | `b_u` |
|---:|---:|---:|
| `-L` | `(v0+gamma^2)/(2L^2)` | `-gamma/(2L)` |
| `0` | `1-(v0+gamma^2)/L^2` | `0` |
| `L` | `(v0+gamma^2)/(2L^2)` | `gamma/(2L)` |

Thus `p_u(z gamma)=a_u+z b_u`, with the equivalent all-atom formula
`b_u=gamma u/(2L^2)`.

For every `u in {-L,0,L}` and `r in {-1,+1}`, the complete raw masses are

```text
P_0,z(u,r)=1/2(a_u+z b_u)(1+r z eta/A),
P_1,z(u,r)=1/2(a_u+z b_u)(1+r Delta u/A).
```

There are no hidden atoms. The treatment factors are strictly positive by
the channel certificate. The outcome factors lie strictly between zero and
two because `eta<A` and `Delta L<A`. Hence all four components have the same
six-atom observation support and every mass is positive.

For fixed `u`, summing over `r` returns `a_u+z b_u`; summing over `u` gives
one. This proves normalization separately for both labels and both signs.
The verifier independently rejects a perturbed raw normalization.

