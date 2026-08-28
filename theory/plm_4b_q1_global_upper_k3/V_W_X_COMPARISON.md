# Audited `V/W/X` Comparison

Define

```text
A=a+s^2, B=b+t^2, D=xy,
M=(s min t)^2, O=t(a min t), P=s(b min s),
X=AB+M+O+P,
V=min(A,D,T_mu,T_pi), W=min(T_mu,T_pi).
```

All budgets lie in `[0,1]`.

## 1. `V<=W<=4V`

The first inequality is immediate because the minimum defining `V` is taken over the two candidates defining `W` and two additional nonnegative candidates.

For the reverse comparison, take any candidate attaining the finite minimum `V`.

- If it is `T_mu` or `T_pi`, then `W=V`.
- If it is `D`, the selector algebra applies to exactly one of `x<=y` and `y<x` and yields `W<=T_selected<=2D=2V`.
- If it is `A`, use `y<=2`, `a^2<=a`, and

  ```text
  ay<=2a<=2A,
  x^2=(a+s)^2<=2a^2+2s^2<=2A.
  ```

  Thus `W<=T_mu<=4A=4V`.

Ties cause no problem: choosing any attaining candidate gives one of these valid inequalities. No ratio is formed when `V=0`.

## 2. `X/5<=V`

It suffices to upper-bound `X` by five times every candidate in `V`.

### Candidate `A`

Since `B<=2`, `AB<=2A`. Also `M<=s^2<=A`, `O<=a<=A`, and `P<=s^2<=A`. Hence `X<=5A`.

### Candidate `D`

Because `A<=x` and `B<=y`, `AB<=D`. Moreover

```text
M<=st<=D, O<=at<=D, P<=sb<=D.
```

Thus `X<=4D<=5D`.

### Candidate `T_mu`

Expanding the product and using budgets at most one,

```text
AB=ab+at^2+s^2b+s^2t^2
  <=a(b+t)+2s^2
  <=2T_mu.
```

Further, `M<=s^2<=T_mu`, `O<=at<=T_mu`, and `P<=s^2<=T_mu`. Therefore `X<=5T_mu`.

### Candidate `T_pi`

Symmetrically, `AB<=b(a+s)+2t^2<=2T_pi`, while `M<=t^2`, `O<=t^2`, and `P<=bs` are each at most `T_pi`. Hence `X<=5T_pi`.

Taking the minimum gives `X/5<=V`. In particular, `V=0` forces `X=0`.

## 3. `V<=6X`

We exhibit one candidate bounded by `6X` in six exhaustive regimes. Throughout, `ab<=AB`.

1. `a>=t`, `b<=s`: choose `T_pi`. Here `O=t^2`, `P=bs`, `b^2<=bs`, and `bt<=ab`. Expanding `T_pi` yields

   ```text
   T_pi=ab+bs+b^2+2bt+t^2<=3AB+2P+O<=6X.
   ```

2. `a<=t`, `b>=s`: choose `T_mu`. Here `O=at`, `P=s^2`, `a^2<=at`, and `as<=ab`, so

   ```text
   T_mu=ab+at+a^2+2as+s^2<=3AB+2O+P<=6X.
   ```

3. `a>=t`, `b>=s`, `a>=b`: choose `T_pi`. Since `s<=b<=a` and `t<=a`, each of `bs,b^2,bt` is at most `ab`, while `O=t^2`. Thus `T_pi<=5AB+O<=6X`.

4. `a>=t`, `b>=s`, `a<=b`: choose `T_mu`. Since `t<=a<=b` and `s<=b`, each of `at,a^2,as` is at most `ab`, while `P=s^2`. Thus `T_mu<=5AB+P<=6X`.

5. `a<=t`, `b<=s`, `s<=t`: choose `T_mu`. Now `a^2<=at=O`, `as<=at=O`, and `s^2=M`, so `T_mu<=AB+4O+M<=6X`.

6. `a<=t`, `b<=s`, `t<=s`: choose `T_pi`. Now `b^2<=bs=P`, `bt<=bs=P`, and `t^2=M`, so `T_pi<=AB+4P+M<=6X`.

The first two regimes cover opposite signs of `(a-t)` and `(b-s)`. When both are nonnegative, regimes 3--4 exhaust by comparing `a,b`; when both are nonpositive, regimes 5--6 exhaust by comparing `s,t`. Equality may enter either adjoining proof, so the list covers all points.

## 4. Consequence and boundary attacks

Combining the preceding inequalities,

```text
V<=W<=4V<=24X.
```

If any of `a,s,b,t,x,y` is zero, every invoked inequality remains a polynomial weak inequality. If `A`, `D`, `T_mu`, or `T_pi` is an active minimum, the corresponding attaining-candidate proof above applies; multiple minima require no unique choice. Hence all specifically requested zero, dominant-candidate, and tie boundaries are covered without continuity or division arguments.

