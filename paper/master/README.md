# PLM-4B Full Technical Master

Status: `FULL_TECHNICAL_MASTER` for phase
`PLM-4B-FULL-MASTER-M0`. This directory is the single source of truth for
paper content. It is not a nine-page conference cut, and no file under
`paper/iclr2027/` is created or implied.

## Scientific scope

The manuscript proves the M1 expected-absolute-error minimax law

\[
n^{-1/2}+(a+s^2)(b+t^2)+(s\wedge t)^2
+t(a\wedge t)+s(b\wedge s)
\]

for the bounded, known-budget partially linear experiment. It contains the
two independent O/P lower mechanisms, the source-attributed anchored lower,
the TAME-near O/R upper closure, the measurable-selector construction,
boundaries, limitations, and every proof in one PDF. It makes no adaptive,
arbitrary-uncoded-class, polynomial-time, practical-superiority, or general
semiparametric-functional claim.

## Directory map

- `main.tex`, `macros.tex`: manuscript root and unique notation source.
- `sections/01_*.tex`--`sections/08_*.tex`: full main narrative.
- `appendices/A_*.tex`--`appendices/I_*.tex`: complete proof integration.
  `C_complete_upper.tex` includes two intentionally split upper-proof files.
- `figures/`: analytic capacity-saturation figure in PDF, SVG, PNG, plus its
  deterministic Python source.
- `tables/`: regime and theorem-level prior-work tables.
- the five `*_INDEX.md`/`*_LEDGER.md` files and `FULL_MASTER_QA.md`: claim,
  proof, citation, notation, and production audits.

## Template provenance

The official ICLR 2027 author guide and its advertised archive URL were
checked on 2026-08-14. The advertised
`https://github.com/ICLR/Master-Template/raw/master/iclr2027.zip` returned
404, and official repository commit
`a28d335b0d46a3c39b205704a65faf41c9748433` exposed archives only through
ICLR 2026. Therefore this master uses the latest attainable official style
archive, `iclr2026.zip` (SHA-256
`B6D63B29992E153F804BB6D170C57DB156C011B5BEDF96A9F31D58813B909ACF`),
as a temporary formatting basis. The vendored style and bibliography files
have SHA-256 values
`A4852F68E080D6C5245057CA2039100B409E31727898AA93C03D78DDB84374A3`
and
`2D67552DB7ED38CCFCCB5957B52F95656E25C249724761D3CF5F7922AD1844C5`.
The anonymous review header is explicitly labeled ICLR 2027. Before any
submission cut, the released 2027 archive must replace this temporary basis
and the full layout audit must be rerun.

## Build and reproduction

Run from this directory with a LaTeX engine that supports the official style:

```text
tectonic --keep-logs --keep-intermediates main.tex
```

The frozen build used Tectonic 0.17.0 and the official Tectonic TeX bundle.
The bibliography is a byte-identical copy of the verified project
bibliography (SHA-256
`3BF551E7F008DA22B89A0AFD33CB06B65C658E54C6BC9B91526204CA94E2888C`).
The final PDF is 19 letter-size, unencrypted pages, SHA-256
`BF3ED854E1E8A72399E2B2EFCE9DF585A1300174C530E23E79752A5F0C0575AE`.

The figure is generated from analytic formulas, not data. No experiment is
needed or reported. The manuscript includes anonymous AI-use and theoretical
reproducibility statements.
