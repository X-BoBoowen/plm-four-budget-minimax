# K9 Three-Point Channel

Fix a strict-interior `rho` and abbreviate `v0=v_-`, `m=m_rho`, and `L=L_rho`.
K5 is used only for the three inequalities

`m>0`, `Lm<=v0/4`, `v0+m^2<L^2`, and `L+m<B0`.

K9 uses the smaller means `m_x=+/- z eta`, where
`eta=mb/4<=m/4`.  For either sign, the side-atom numerator obeys

`v0+eta^2-L eta >= v0-Lm/4 >= 15v0/16>0`.

Also `v0+eta^2<v0+m^2<L^2`, so the zero atom is strictly positive.  Thus
all three probabilities are positive and their displayed algebra gives

`p_+(m_x)+p_0(m_x)+p_-(m_x)=1`,

`E[T|X]=L[p_+(m_x)-p_-(m_x)]=m_x`,

`E[T^2|X]=L^2[p_+(m_x)+p_-(m_x)]=v0+m_x^2`,

`Var(T|X)=v0`.

For label 0, `m_x=z eta`; for label 1, `m_x=-z eta`.  Hence every label,
coordinate and sign has exactly the same conditional treatment-residual
variance `v0=v_- in [v_-,v_+]`.  Moreover `|T|<=L<B0` and
`|u|=|T-m_x|<=L+eta<L+m<B0`.

This is a fresh substitution into the raw K5 channel, not an assertion that
K5 or K6 proves the K9 lower bound.
