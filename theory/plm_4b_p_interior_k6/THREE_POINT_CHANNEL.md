# Frozen Three-Point Treatment Channel

Fix an arbitrary strict-interior tuple and abbreviate

```text
v0=v_-,
M=min{1/64,v0/(4B0),(B0-sqrt(v0))/4},
L=sqrt(v0)+2M.
```

K5 proves

```text
M>0,
v0+M^2<L^2,
LM<=v0/4,
L+M<B0.
```

For every `|m|<=M`, define on `t in {-L,0,L}`

```text
p_L(m) =(v0+m^2+Lm)/(2L^2),
p_-L(m)=(v0+m^2-Lm)/(2L^2),
p_0(m) =1-(v0+m^2)/L^2.
```

The inequalities above give strict positivity at all three atoms: for the
side atoms,

```text
v0+m^2-L|m| >= v0-LM >=3v0/4>0,
```

and for zero, `v0+m^2<L^2`. They sum to one and direct calculation gives

```text
E[T|X]=m,
E[T^2|X]=v0+m^2,
Var(T|X)=v0.
```

Moreover `|T|<=L<B0` and for `u=T-m`,

```text
|u|<=L+|m|<=L+M<B0.
```

K6 uses only `m=z eta` and `m=-z eta`, where
`eta=(M/4)(b wedge s)<=M/4`. Hence every label, coordinate, sign, and
mixture component has the same exact residual variance `v0` and the same
fixed support.

