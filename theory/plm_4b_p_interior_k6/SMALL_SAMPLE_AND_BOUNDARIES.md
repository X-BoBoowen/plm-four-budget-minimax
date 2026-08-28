# Small-Sample and Boundary Closure

Let

```text
c_q,rho=3d_rho/8,
c_np,rho=M/(4096v0),
c_P,rho=min{c_np,rho,c_q,rho/4}>0.
```

## Exhaustive all-`n` split

1. If `n>=16` and `s^2>=q`, the fuzzy-mixture theorem gives
   `R>=c_np,rho s(b wedge s)`.
2. If `s^2<q`, then `s(b wedge s)<=s^2<q`, and the native parametric lemma
   gives `R>=c_q,rho q>c_q,rho s(b wedge s)`.
3. If `n<16`, then `s(b wedge s)<=1<=4q`, and the native parametric lemma
   gives `R>=c_q,rho q>=c_q,rho s(b wedge s)/4`.

The cases cover every integer `n>=1`. Different public pairs are permitted
because each lower-bounds the same outer-supremum minimax number; their Bayes
risks are never added.

## Named boundaries

- `s=0` or `b=0`: the P term and `Delta` are zero; the inequality is direct.
- `b<<s`: `w=b`, and target gap is linear in `sb`.
- `b>>s`: `w=s`, and target gap is `s^2`.
- `n=1`: the parametric branch applies.
- `n=16` and `s^2=q`: the nonparametric branch includes equality.
- Singleton `[v_-,v_-]`: both labels use exact variance `v0=v_-`.
- `v_->0`: every fixed tuple has positive `M` and `c_P,rho`; no constant is
  claimed uniform over tuples.
- `v_->B0^2` from below: `M` and the P constant may tend to zero, consistently
  with the saturated parametric phase.

## All-`n` theorem

For every fixed strict-interior tuple, every `n>=1`, and every budget tuple,

```text
R_n,rho^pair(a,s,b,t)>=c_P,rho s(b wedge s).
```

