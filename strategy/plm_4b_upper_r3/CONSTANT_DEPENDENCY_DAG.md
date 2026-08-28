# Frozen Constant-Dependency DAG

Freeze time: `2026-08-14T17:15:11.6196674+08:00`.

Status: `FROZEN / ACYCLIC BY CONSTRUCTION / CLOSURE UNPROVED`.

## Rounding operators

For `z>0`, define

\[
\operatorname{up2}(z)=2^{\lceil\log_2(1\vee z)\rceil}.
\]

Every node below is finite whenever the fixed regularity tuple is finite.

## Nodes in topological order

1. **Base:** `B0,v_-,v_+,c_rad`.
2. `C_rad=up2(8 c_rad+8)`.
3. `K_0=up2(2^14 B0^8(1+v_-^{-2}+v_+^2)C_rad^2)`.
4. `K_H=up2(64 K_0)`.
5. `K_fit=up2(64 K_H B0^2(1+v_-^{-1}))`.
6. `K_cmp=up2(64(K_H+K_fit)B0^2(1+v_-^{-2}))`.
7. `K_obj=up2(32(K_cmp+1))`.
8. `K_den=up2(64(K_H+K_fit+K_cmp)B0^4(1+v_-^{-2}))`.
9. `K_cal=up2(64(K_H+K_cmp+K_obj+K_den)B0^4)`.
10. `K_noise=up2(32(K_H+K_obj)B0^4)`.
11. `K_lambda=up2(16(K_cmp+K_cal+K_obj+1))`.
12. `K_d=up2(64(K_fit+K_cmp+K_cal+K_den+K_noise+1)\sqrt{K_lambda})`.
13. `K_tol=up2(16 B0^2 K_d/\sqrt{K_lambda})`.
14. `K_rate=up2(128(K_d+K_cal+K_noise+K_tol+K_lambda+1)B0^4)`.
15. `K_fail=up2(64(K_H+K_fit+K_den+1))`.
16. `K_exp=up2(16(K_rate+K_fail+1))`.
17. `K_eta=up2(1+max{64,64K_den/v_-,K_d/B_pi,K_d/B_all,8\sqrt{K_lambda}})` and `eta=K_eta^{-1}`.

Here `B_pi=2B0` and `B_all=6B0` are derived base envelopes.

## Edges

```text
Base -> C_rad -> K_0 -> K_H -> K_fit -> K_cmp -> K_obj
                                      \-> K_den -> K_cal
K_obj ------------------------------------^       |
K_H,K_obj -> K_noise                             v
K_cmp,K_cal,K_obj -> K_lambda -> K_d -> K_tol -> K_rate
K_H,K_fit,K_den -> K_fail ----------------------> K_exp
K_den,K_d,K_lambda,Base -> K_eta -> eta
```

No node depends on a later node. In particular, `eta` is last and cannot be
used to enlarge any preceding proof constant.

## Frozen tuning consequences to be proved

The safe rule and `eta<=min{B_pi/K_d,B_all/K_d}` should imply
`d_pi>=K_d bar_s` and `d_all>=K_d bar_t`, hence

\[
0<\lambda_O,\lambda_R\le K_\lambda/K_d^2\le1/16.
\]

Since `bar r>=C_rad h_n`, `d<=B_all`, and `tau_n=n^-12`, it should also imply
`sqrt(tau_n/lambda)<=K_tol q`. These are closure obligations, not assumptions.

