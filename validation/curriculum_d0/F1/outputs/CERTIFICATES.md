# F1 exact output

Evidence: `EXACT PROOF` unless marked otherwise.

```
actual_swap        = (-7/4, 0, -49/16)
fixed_cell_swap    = (0, 0, 0)
gate_event_residual= (-7/4, 0, -49/16)
identity_residual  = (0, 0, 0)
risk(AB)           = 1
risk(BA)           = 1285/256
gate boundary      = eta 1/3
```

Coverage suite (`CERTIFIED FINITE`): exact rational executions covered
`(d,m,n,epochs)=(1,1,2,1),(1,2,3,2),(2,3,4,2)` and respectively all
`2,6,24` sample permutations.  These checks include zero/nonzero bias,
identical/nonidentical neurons, and separable/nonseparable declared cases.

