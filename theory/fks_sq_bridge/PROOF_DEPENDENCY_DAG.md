# Proof Dependency DAG

This DAG was frozen before `PRIMARY_REPAIR_ROUTE.md` and `FINITE_FALSIFIER.md` were created.

```text
Abbe et al. bSGD -> SQ (C0) ----+
                                 +--> KM Theorem 3.3 (C12)
Blum SQ-dimension bound (C1) ---+              ^
                                                |
Sherstov product discrepancy (C2)               |
  -> 2-bit protocol (C3)                        |
  -> oracle-aided average predictor (C4)        |
  -> oracle removal / marginal resampling (C5)  |
  -> Eq. (7) conditioned-prior upgrade (C6)     |
  -> fixed-rho to simultaneous-rho (C7)         |
  -> Random Feature Lemma A.4 (C8)              |
  -> sequential boosting (C9)                   |
  -> shared embedding distribution E (C10)      |
  -> SQ-to-ADC Theorem 4.1 (C11) ---------------+
             |
             +--> infinite ADC/DC separation (C13)
```

## Necessity and earliest-failure ordering

1. C0 and C1 do not imply any embedding result without C11.
2. C2 and C3 supply only average correlation under a product distribution.
3. C4 still uses a label `f(x)` from the realized target, so it is not a random feature distribution legal for ADC.
4. C5 is the first step that purports to remove that target access while preserving advantage. Every later random-feature node needs it or an alternative lemma of equal force.
5. Even if C5 were repaired, C6/C7 and C10 would remain separate proof obligations; therefore a repair of C5 alone would not certify C11.

## External theorem interfaces

- Sherstov: `sq(A)` versus inverse product discrepancy; no target-independent feature sampler.
- Freund--Schapire: sequential weak-to-strong conversion given a weak learner for each current reweighting distribution; no ex ante shared random-feature map distribution.
- Abbe et al.: bSGD/SQ simulation; no SQ-to-ADC representation.
- Kamath--Montasser--Srebro: legal probabilistic dimension quantifier order, which makes target- or distribution-indexed samplers inadmissible.

