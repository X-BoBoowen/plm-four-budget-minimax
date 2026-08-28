# Three-Point Treatment Channel

## Frozen notation

Fix `rho=(B0,v_-,v_+,c_rad)` with `B0>=3`, `0<v_-<B0^2`, and
`v_+>=v_-`.  Write

`v=v_-`,

`m=min{1/64,v/(4B0),(B0-sqrt(v))/4}`,

`L=sqrt(v)+2m`, `w=s wedge t`, and `gamma=mw/4`.

Strict interior gives `m>0`.  Moreover

`L <= (B0+sqrt(v))/2 < B0`,

`gamma <= v w/(16B0) <= v/(16B0) < sqrt(v)/16`,

and

`L+gamma <= sqrt(v)+9m/4 < B0`.

## Exact channel

For a sign `z in {-1,1}`, put `m_z=z gamma` and, on
`T in {-L,0,L}`, set

`p_+(m_z)=(v+m_z^2+Lm_z)/(2L^2)`,

`p_-(m_z)=(v+m_z^2-Lm_z)/(2L^2)`,

`p_0(m_z)=1-(v+m_z^2)/L^2`.

They sum exactly to one.  Every probability is strictly positive.  Indeed,

`L^2-(v+gamma^2)=4m sqrt(v)+4m^2-gamma^2>0`,

while the smaller side numerator obeys

`v+gamma^2-Lgamma > v-Lgamma > 15v/16>0`,

because `L<B0` and `gamma<=v/(16B0)`.

Direct summation gives

`E[T|z]=L(p_+-p_-)=z gamma`,

`E[T^2|z]=L^2(p_++p_-)=v+gamma^2`,

and therefore

`Var(T|z)=v=v_- in [v_-,v_+]`.

Both K10 labels use this same channel.  Thus conditional treatment-residual
variance is label-independent, not merely bounded in the same interval.

Finally `|T|<=L<B0` and

`|T-E[T|X]|<=L+gamma<B0`.

No margin stronger than the frozen strict-interior assumption was used.
