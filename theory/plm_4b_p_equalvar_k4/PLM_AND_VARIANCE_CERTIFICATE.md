# PLM and Exact-Variance Boundary Certificate

Fix the frozen, law-nonempty regularity tuple

```text
rho_*=(B0,B0^2,B0^2,c_rad),  B0>=3.
```

For any legal law and almost every `X`,

```text
0 <= B0^2-u^2,
E[B0^2-u^2|X]=B0^2-E[u^2|X]=0.
```

A nonnegative random variable with zero conditional expectation is zero almost surely, so `u^2=B0^2` conditional on `X`. Because `E[u|X]=0`,

```text
P(u=B0|X)=P(u=-B0|X)=1/2.
```

Now `T=pi(X)+u` and `|T|<=B0`. Both signs have positive conditional probability, so

```text
pi(X)+B0<=B0  implies pi(X)<=0,
pi(X)-B0>=-B0 implies pi(X)>=0.
```

Therefore every legal law satisfies

```text
pi(X)=0,
E[T|X]=0,
E[T^2|X]=B0^2.
```

This proves exact common variance but also removes the propensity direction entirely. It is not specific to the three-point route.

For the outcome equation `Y=beta T+mu(X)+epsilon`, conditional orthogonality gives

```text
E[T mu(X)]=0,
E[T epsilon]=E[T E(epsilon|X,T)]=0,
E[TY]=beta B0^2.
```

Thus `beta=E[TY]/B0^2` for every legal law in every public pair at `rho_*`.

