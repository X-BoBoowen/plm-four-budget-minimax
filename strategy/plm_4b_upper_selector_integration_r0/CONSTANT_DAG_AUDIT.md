# PLM-4B Upper Selector Integration R0 Constant-DAG Audit

Completed: `2026-08-27T17:49:26.9865456+08:00`.

## Parsed order

The final Appendix B yields the following acyclic definition/use order:

```text
C_f -> C_J -> K_{1,*} -> C_rad -> K_lambda -> K_d
    -> B_pi -> B_all -> vartheta_rho -> delta_rho
    -> h_n -> bar{s} -> bar{t} -> rho_n -> tau_n
    -> K_sq -> c_sq -> L_pi -> L_mu
    -> d_pi -> lambda_O -> C_u -> K_8^*
    -> d_all -> lambda_R -> L_R -> K_m^*
    -> K_5,...,K_13,C_O,C_R,C_rho.
```

`K_{1,*}` is the finite maximum of the primitive radius constants before any
fitted index is substituted. `C_J` depends only on the fixed theorem tuple.
Therefore `C_rad` is fixed upstream and neither it nor `K_lambda`, `K_d`,
`vartheta_rho`, or `delta_rho` depends on downstream oracle constants.

## Case and dependency separation

- Lowercase `c_rad>0` is a model parameter in `rho`.
- Uppercase `C_rad` is a proof/estimator inflation constant.
- The manuscript states their distinction before either is used for routing.
- `K_5,...,K_13,C_O,C_R,C_rho` may absorb the fixed tuning but do not redefine
  or enlarge it.
- Each of `K_lambda`, `K_d`, `vartheta_rho`, and `delta_rho` has exactly one
  definition in Appendix B.

## Machine audit

`test_constant_dag_parser.py` passes `3/3`:

1. the repaired source is acyclic and upstream-to-downstream;
2. a downstream `K_d` redefinition is rejected;
3. the old C6-R1 Appendix B fails because the frozen nodes are absent.

The source/mutation validator separately rejects any post-definition retuning.
Disposition: `CONSTANT DAG VERIFIED; NO CIRCULAR OR POST-DATA TUNING`.

