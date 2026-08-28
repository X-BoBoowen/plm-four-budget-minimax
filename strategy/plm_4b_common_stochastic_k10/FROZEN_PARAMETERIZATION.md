# Frozen K10 Parameterization

Status: `IMMUTABLE AFTER 2026-08-23T21:59:00.7059335+08:00`.

Put

`v0=v_-`,

`m_rho=min{1/64,v0/(4B0),(B0-sqrt(v0))/4}`,

`L_rho=sqrt(v0)+2m_rho`, `w=s wedge t`, `q=n^(-1/2)`.

## Nonparametric branch

Freeze

`n>=16`, `w^2>=q`, `w>0`, `N=2n`, `A=B0/2`,

`gamma=m_rho w/4`, `eta=w/256`,

`Delta=gamma eta/(v0+gamma^2)`,

`p=ceil exp(64Nw^2)`.

Let `D=ceil(log2(p+1))`, let `X` be uniform on `{-1,+1}^D`, and choose the
first `p` distinct nonconstant Walsh characters `phi_1,...,phi_p`. The latent
truth is `z=sigma phi_j`.

For a channel mean `m`, treatment has support `{-L_rho,0,L_rho}` and

`p_+(m)=[v0+m^2+L_rho m]/(2L_rho^2)`,

`p_-(m)=[v0+m^2-L_rho m]/(2L_rho^2)`,

`p_0(m)=1-[v0+m^2]/L_rho^2`.

Both labels use `pi_l=z gamma`. Their remaining parameters are

- label 0: `beta_0=0`, `mu_0=z eta`;
- label 1: `beta_1=Delta`, `mu_1=0`.

Given `(X,T=u)`, `Y=Ar`, `r in {-1,+1}`, with

`P(r|X,T=u)=1/2[1+r(beta_l u+mu_l(X))/A]`.

Before label, coordinate, sign and law are chosen, freeze the one public pair

`G_pi={sigma gamma phi_j:j in [p], sigma in {-1,+1}}`,

`G_mu={0} union {sigma eta phi_j:j in [p], sigma in {-1,+1}}`.

## Small branches

- `w=0`: zero target;
- `n<16`: only the certified K6 native-`q` lower may be used, with
  `w^2<=1<=4q`;
- `n>=16` and `w^2<q`: only the same native-`q` lower may be used.

## Frozen target constant

`d_rho=min{B0/16,B0/(16sqrt(v0))}` and
`c_q,rho=3d_rho/8` are inherited only from the certified K6 native-`q`
theorem. The candidate final constant is exactly

`c_M,rho=min{m_rho/[8192(v0+m_rho^2/16)],c_q,rho/4}`.

No support, coefficient, factor, exponent, class member or branch threshold
may be changed after observation.
