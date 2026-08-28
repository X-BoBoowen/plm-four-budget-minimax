# Constant dependency DAG

All arrows below mean deterministic dependence; no node depends on \(n\), budgets, the public pair, or the unknown law.

```text
rho=(B0,v_-,v_+,c_rad)
 |-- K3-R1 primitive envelope/concentration constants
 |     `-- eta(rho) --> C_star(rho)=C_rho
 |
 |-- d_rho=min{B0/16,B0/(16 sqrt(v_-))}
 |     |-- c_q=3 d_rho/8
 |     |-- radius caps in c_P,c_O,c_ab
 |     `-- c_M cap=c_q/4
 |
 `-- m_rho=min{1/64,v_-/(4B0),(B0-sqrt(v_-))/4}
       |-- c_P=min{m/(4096v_-),3d/32}
       |-- c_O=min{m/[8192(v_-+m^2/16)],3d/32}
       |-- c_ab=min{3m/(8192v_-),3d/32}
       `-- c_M=min{m/[8192(v_-+m^2/16)],c_q/4}

c_min=min{c_q,c_P,c_O,c_ab,c_M}
 `-- c_rho=c_min/10
```

The symbol \(m_\rho\) is the K5/K9 interior slack (called \(M_\rho\) in some protected files); this file changes notation only to avoid collision with the rate term \(M=(s\wedge t)^2\). No protected source is edited. Positivity follows from \(B_0\ge3\), \(v_->0\), and \(v_-<B_0^2\). The upper constant may depend on \(v_+\) and \(c_{\rm rad}\); the displayed lower constants need not.

