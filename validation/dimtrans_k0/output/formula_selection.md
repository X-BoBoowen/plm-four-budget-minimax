# Exact formula-selection record

The frozen priorities first select the two primal orbits `(1,2)`, because
they are the minimum-size support and exactly continue A0.

With `N_n=n^2a_n`, the degree-zero continuation `N_n=48/25` is rejected by
exact exploration at `n=13`:

```text
x_2 = -288/75575
c - 1/(2n-1) = -229/3627600
```

The next lowest-degree nonconstant deficiency has

```text
2 - N_n = kappa/(n+1).
```

The A0 value fixes `kappa=2/5`.  This yields

```text
a_n = 2(5n+4)/(5n^2(n+1))
b_n = (5n^2-5n-8)/(5n(n+1)).
```

It passed exact exploration for every `4<=n<=64` and was the sole promoted
general formula.  Higher-degree continuations were not promoted or tested by
the frozen adversarial falsifier.
