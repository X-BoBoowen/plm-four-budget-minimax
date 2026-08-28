# F3 exact output

For the frozen two-epoch witness:

```
AB characteristic coefficients:
(1,
 -8322801/8388608,
 -25928678327457/2251799813685248,
 6485682803873/1125899906842624)
Sturm roots in (-1,1): 3

BA Sturm roots in (-1,1): 2
p_BA(2) < 0 < p_BA(3), hence one root in (2,3)
```

Diagnostics only (`HEURISTIC`): `rho_AB≈0.9979093587`,
`rho_BA≈2.6881866965`.

Finite coverage (`CERTIFIED FINITE`): all `2,6,24` permutations for the
declared `n=2,3,4` cases; `d=1,2`, `m=1,2,3`, one/two epochs,
zero/nonzero bias, identical/nonidentical neurons.  The `n=2` separable case
had one exact risk and one gate path; the `n=3` conflicting-label case had two
exact risks with one gate path; the `n=4` XOR case had four exact risks with one
gate path.  This last pair of counts confirms fixed-cell order sensitivity and
is not credited as activation-access evidence.

