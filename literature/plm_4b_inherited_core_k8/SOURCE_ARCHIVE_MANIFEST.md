# K8 Source Archive Manifest

Retrieval time: `2026-08-23T20:39:25.9269419+08:00`.

All files below are stored under
`literature/plm_4b_inherited_core_k8/sources/`. “Hard classes” means actual
definitions/certificates sufficient for the `ab` or `M` transfer, not the
generic phrase “L-infinity balls and sparse linear models.”

## Downloaded records

| Local file | URL | Bytes | SHA-256 | MIME/type | Primary | A.1 proof | Hard classes | Raw law/divergence/testing |
|---|---|---:|---|---|---:|---:|---:|---:|
| `gu2026_abs.html` | `https://arxiv.org/abs/2606.06368` | 44,143 | `CE0701B312D17FDD666893591577CF13A035B11AB8A35C0D29FE0D2F6823BF5D` | text/html | yes | no | no | no |
| `gu2026_html_v1.html` | `https://arxiv.org/html/2606.06368v1` | 609,435 | `165A3CC0CC471AF226A7DE37559C9D8C6583D8AAC1C1553E23265C4D89C8F6D4` | text/html | yes | no | no | no |
| `gu2026_v1.pdf` | `https://arxiv.org/pdf/2606.06368v1` | 984,060 | `AAE23C43852FD85CA2CBCDF218B36844A2FFAB1819F187E16A0DA62F875B99AD` | application/pdf | yes | no | no | no |
| `gu2026_source_v1.tar` | `https://export.arxiv.org/e-print/2606.06368v1` | 251,820 | `A810DBC1C1FBB59CE3A5230EE23768216BC51C9ADA8B9C785386BE11C352A685` | application/gzip tar archive | yes | no | no | no |
| `yihong_gu_research.html` | `https://sites.google.com/view/yihongg/research` | 150,554 | `12C86C6127654831716D03298D36A165B0318892CE04683B095D6083778F212D` | text/html | author page | no | no | no |

The author page lists the manuscript with a single arXiv link. It contains no
occurrence of “supplement” and no second file/link for this work.

## Complete extracted source inventory

| File | Bytes | SHA-256 | Function | A.1 proof / transfer evidence |
|---|---:|---|---|---|
| `00README.json` | 213 | `D1F6B1A71C9ACCB812EC5121D1FFF7910C025CA7BB201948BACDB40941BC14E5` | arXiv build manifest; names only `main.tex` as top level | none |
| `abstract.tex` | 1,984 | `DAA651490278566EF9091E8CB88E9082208B5952C72B50275676E474FF5BFA49` | abstract | none |
| `append.tex` | 8,845 | `A69A21B49E3544EEDA65F50D3709D0B0570E6B03400DE16F92C38385BDAE897E` | Appendix A/B statements | Theorem A.1 statement and generic hard-class sentence only; no proof |
| `authors.def` | 1,594 | `5EAB5E4664CED23A98D309BCFF9B1A7F11CEE5E1C4DDE0D067BF3CCFC66BDA3B` | author metadata | none |
| `keywords.tex` | 684 | `814BC874AA1FD5BA93F46547EE11F7CF04A0633451A054A2E76BAE09363AF185` | keywords | none |
| `main.bbl` | 14,898 | `8353BB294B45A5EF627146F2D10D8998169AC82519DC7624029445BAAAFCBAD9` | rendered bibliography | citations only |
| `main.tex` | 2,081 | `19BC97E6683EC4BD7F7281CD11A06FBCD771AD3CC14F673B5B02D31B06EA4AC0` | top-level build file | lines 76--81 comment out the supplement and `\input{supp.tex}` |
| `text.tex` | 76,093 | `2895C70FF67EE7C214BA72C3FE3D4DD7512F7394053A2E331D81C9C62D1FDB09` | main text, definitions, theorem statements | states proofs are in supplement; contains no proofs; Proposition 3.1 statement is one-nuisance only |
| `tptstyle.sty` | 9,085 | `F4D8F56AFA4E87A342AB45827B0A72895DE764ECCE08D38FD44A5655F2B090FA` | style and supplement aliases | none |
| `figs/minimax-traj.pdf` | 21,449 | `61E1C5FD74E5752CA626F5C4459609899200DB3D536A3CB24C45C4B92BCA4690` | figure | none |
| `figs/rate-fig.pdf` | 228,482 | `B45CF772227B2BCDF5600CBD07FAC38DB3AA1500BA3705515A5ED207C4F14FFD` | figure | none |
| `figs/theta-error.pdf` | 22,078 | `F3F684771CB09102F1686D1E7B8B0C8CD89013BDB68A7C9AC6F3BFB96505B5BB` | figure | none |

There is no `.bib` source file, `supp.tex`, supplement PDF, proof directory,
or hidden included TeX file in the archive. The rendered `.bbl` is present,
so the absent bibliography source is not material to theorem recovery; the
absent supplement is material.

