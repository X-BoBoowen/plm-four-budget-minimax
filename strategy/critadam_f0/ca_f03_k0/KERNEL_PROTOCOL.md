# CA-F03-K0 Kernel Protocol

## 1. PI authority and lineage

- PI decision: `ACCEPT CA-F03-PD1 DESIGN REJECTION — DO NOT EXECUTE PD1`.
- New authorization: `CA-F03-K0 — CLIPPED-TANGENT EXTREMAL-FAMILY KNOCKOUT`.
- Semantic freeze time: `2026-08-11T14:34:23.0099602+08:00`.
- Status: `FROZEN BEFORE K0 DERIVATION OR COMPUTATION`.
- Authority attachment SHA-256:
  `73AAF80C93C0AC2F90E619A33672CD474B5ED196DE4A58AE266861B70DAEBFDA`.

K0 is a new single-object kernel, not a PD1 amendment. PD1 remains rejected,
unexecuted, and zero-credit. K0 does not modify `CA-F03`, its class, Adam
schedule, accuracy, or horizon.

## 2. Verified authority inputs

- F0 final:
  `3C2EDDC814E684D338B9B74DF37F1BBD4D74B47AE904ED2BCCBD518373429334`;
- formulation-card slate:
  `09886CC23C08AD9994DCCD72A9EBDB7F5763DBAA1290921E7D54A5855E0722D7`;
- immutable CA-F03 byte slice:
  `FAFF90F65607DF5859B00922F4D1381CD1FDE16079E08E2E6DF35379415896D4`;
- PD1 protocol:
  `E6D54027DC873C38CA13D5D7E7AE9B08C351086D89363C2D5FEA4B543C8BE97F`;
- PD1 final design decision:
  `6204434C5D0B3E22BAE1F4E95E48C17979376335B17C918DDED841F943221056`;
- PD1 first-step risk:
  `00D35B9632B528FFD4C3DA0D6CEE773437DA057A1BD79E6CDF289266C113E07D`;
- PD1 hostile specification:
  `84562B6400774891632135C60250D8D3054AD05DE00C77A9B0745EC57AD99BC5`;
- C0 source reconstruction:
  `EC15E21D9DEA779FD218920A283D8C9024B67B85244F1A259ABD61733BC03F13`;
- C0 proof map:
  `E6743AF4E918D1A42B0BE779607BF06A74B50DA1C8C04599B016F1E368F7E904`;
- C0 lineage matrix:
  `885C5330BD2E8F3F6E2733035C1511E9503BF9A28B7B3143D62C0902CB99F1CD`;
- pre-K0 decision log:
  `276B7046AD55FBB9574B3A4C35796E9A3BFBB6A3B2EBC50DF503E8DFED11D074`;
- pre-K0 project state:
  `D90A622643CAEEB09E4B3DDB8C3797D3B591A7E79A166DA1BDAC310537A037FF`.

No unexplained mismatch was found.

## 3. Unique frozen family

For every `kappa>=10`, fix

```text
L0=L2=epsilon=d=1,  Delta=kappa,
M_kappa=sqrt(exp(2kappa)-1),
a_kappa=atan(M_kappa),
x_1=a_kappa.
```

The only gradient and primitive are

```text
g_kappa(x) = -M_kappa,              x < -a_kappa,
             tan(x),                |x| <= a_kappa,
             M_kappa,               x > a_kappa;

f_kappa(x) = -log(cos x),           |x| <= a_kappa,
             kappa+M_kappa(|x|-a_kappa), |x|>a_kappa.
```

The endpoint values use the inner branch but agree with the outer limits.
No smoothing, proper-domain barrier, changed endpoint, plateau, second well,
extra cell, finite approximation, or replacement family is allowed. A
legality failure terminates K0 without repair.

## 4. Immutable Adam recursion and target

Use exactly

```text
m_t=0.9m_{t-1}+0.1g_kappa(x_t),
v_t=0.999v_{t-1}+0.001g_kappa(x_t)^2,
mhat_t=m_t/(1-0.9^t),
vhat_t=v_t/(1-0.999^t),
eta_t=1/[64(1+kappa)sqrt(t)],
x_{t+1}=x_t-eta_t mhat_t/(sqrt(vhat_t)+1),
m_0=v_0=0.
```

The frozen horizon and target are

```text
T_kappa=ceil(2^20(1+kappa)^4 kappa^2),
tau_kappa=inf{t: |x_t|<=pi/4}.
```

No uncorrected Adam, signGD, RMSProp, normalized GD, schedule tuning, or
different stationarity test may be substituted.

## 5. Single recurrence representation

All implementations use the scaled state

```text
z_t=pi/2-x_t,
mu_t=m_t/M_kappa,
nu_t=v_t/M_kappa^2,
r_kappa=1/M_kappa.
```

The exact gradient ratio is `h_kappa(x)=g_kappa(x)/M_kappa`; on the positive
inner cell it is evaluated by the overflow-safe identity

```text
h_kappa(x)=r_kappa cot(z),  z=pi/2-x,
```

and by symmetry on the negative cell. The update ratio is

```text
[mu_t/(1-0.9^t)]/[sqrt(nu_t/(1-0.999^t))+r_kappa].
```

Raw `(m,v)` and alternative autonomous approximations are forbidden as
independent recurrence representations. They may appear only in exact
cross-check identities.

## 6. Analysis order and gates

1. Recheck authority and protocol hash.
2. Gate A: prove or refute all ten family-legality clauses.
3. Independently audit `(GG)` with all completeness qualifications.
4. Write failure tests before recurrence implementation.
5. Gate B: exact first step and certified scale bounds.
6. Run only the four locator points `kappa in {10,16,32,64}`.
7. Seek C-N first: an exact/certified nonstationary invariant through the
   complete frozen horizon.
8. If no C-N signal appears, seek C-P for the pre-registered polynomial

```text
P_0(kappa)=ceil(2^18(1+kappa)^2).
```

9. Audit every claimed certificate, apply the terminal, update the log, and
   write `PROJECT_STATE.md` last.

Locator non-hit does not refute C-N. Failure of the proof to establish
`P_0` does not prove super-polynomial behavior.

## 7. Evidence hierarchy

1. exact algebra and exact inequalities;
2. rational/outward-rounded interval certificates;
3. computer-assisted induction with independently checked recurrence
   residuals;
4. arbitrary-precision locator evidence;
5. ordinary floating heuristics.

Only levels 1--3 can support C-N or C-P. Locator output is explicitly
noncertifying. Solver failure, interval explosion, timeout, and search
non-hit are inconclusive.

## 8. Test-first implementation plan

The implementation order is frozen:

1. create `validation/critadam_f0/ca_f03_k0/PROTOCOL.md` with evidence labels;
2. write tests for endpoint continuity, deliberately wrong branch behavior,
   exact first-step identity, bias-correction versus an uncorrected mutant,
   scaled/raw recurrence agreement at safe parameters, stationarity boundary,
   and rejection of locator output as a certificate;
3. run tests and observe the intended missing-module failure;
4. implement the minimum shared scaled recurrence;
5. rerun all tests;
6. run the four locator points and preserve outputs separately;
7. add only certificate code required by the analytic phase argument;
8. test certificate acceptance and deliberate certificate failure before
   producing a certified output.

## 9. Resource budget

- one symbolic/analytic implementation, at most `500` nonblank source lines;
- one interval/certification implementation, at most `700` nonblank source
  lines, both importing the same recurrence definition;
- locator CPU time at most `2 hours` total;
- certification CPU time at most `10 hours` total;
- human derivation at most `30 pages`;
- exactly four locator parameter values and one recurrence representation.

No broad grid, parameter tuning, second family, schedule optimization, or
new network retrieval is allowed.

## 10. C-N and C-P acceptance rules

### C-N

Requires one explicit `kappa>=10` and a level-1--3 certificate of
`|x_t|>pi/4` for every `1<=t<=T_kappa`. A finite prefix, floating cycle, or
objective increase is insufficient. Success immediately stops K0 and kills
only the frozen `CA-F03` schedule.

### C-P

Requires a level-1--3 proof for every real `kappa>=10` that
`tau_kappa<=P_0(kappa)<T_kappa`, controlling bias correction, exponential
gradient collapse, momentum lag, denominator bounds, sign transitions,
outer-cell behavior, `kappa=10`, and `kappa->infinity`.

C-P is only an extremal-family survival signal. It does not establish
`CB-F03`, the full-class theorem, novelty, or an Adam/GD separation.

## 11. Proof-audit obligations

Every certificate must audit units, endpoints, bias correction, `t=1`, large
`t`, `kappa=10`, `kappa->infinity`, `x=0, +/-pi/4, +/-a_kappa`, sign timing,
interval wrapping, evidence labels, an independent recurrence cross-check,
and hostile reconstruction. The most likely error sites are pre-registered as
bias correction, exponential-scale elimination, sign transition, interval
wrapping, horizon induction, and endpoint branch selection.

## 12. Terminal states

Exactly one terminal is allowed:

1. `AUTHORITY OR PROTOCOL FAILURE — STOP`;
2. `FROZEN EXTREMAL FAMILY INVALID — CLOSE CA-F03-K0 WITHOUT REPAIR`;
3. `CA-F03 FALSE — CERTIFIED SAME-CLASS COUNTEREXAMPLE`;
4. `EXTREMAL FAMILY HAS POLYNOMIAL HITTING TIME — LOCAL MECHANISM SIGNAL ONLY`;
5. `KERNEL INCONCLUSIVE — PARK WITHOUT CREDIT`.

## 13. Amendment and credit rules

This protocol is frozen before Gate-A derivation and before every symbolic,
locator, interval, or trajectory computation. It has no result-driven
amendment path. A clerical amendment must be append-only and must state time,
reason, observed results, and affected clause; it cannot change the family,
parameters, recurrence, locator set, `P_0`, budget, evidence hierarchy, or
terminal rules.

K0 may earn only a certified same-family counterexample or a local family
mechanism signal. It cannot award novelty, full-theorem truth, Idea, Program,
abstract, paper, or automatic positive-proof authority.
