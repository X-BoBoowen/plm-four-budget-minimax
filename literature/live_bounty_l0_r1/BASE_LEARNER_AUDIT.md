# Base threshold-learner audit

Status: `FATAL QUANTIFIER GAP — NO ALL-LENGTH ADD/REMOVE LEARNER CERTIFIED`.

This audit uses primary full text, not abstracts or search snippets.  It first
identifies the result actually used by the L0 source chain and then checks the
threshold primitive incorporated by that result.  Neither source is credited
with novelty here.

## 1. L0's concrete source-chain learner

- **Title:** *An \(\widetilde O\)ptimal Differentially Private PAC Learner for
  Concept Classes with VC Dimension 1*.
- **Author:** Chao Yan.
- **Year / venue:** 2025, arXiv:2505.06581v2 (29 July 2025); no archival venue
  is asserted in the source used here.
- **Primary full text:** <https://arxiv.org/pdf/2505.06581>.
- **Relevant results:** Definition 1 / Definition 9, Theorem 9, Algorithm 2
  (`OPTPrivateLearner`), Theorem 10, Corollary 2, and Theorem 11.  Theorem 11
  is the improper learner invoked by the L0 source ledger.  The frozen model
  permits improper output.

### Adjacency

Definitions 1 and 9 say that two data sets “differ on one entry.”  Every typed
privacy/composition statement used by the proof is fixed-length: the PAC input
is \((X\times\{0,1\})^n\), Theorem 7 has mechanisms
\(M_i:X^n\to Y\), and Algorithm 2 takes
\(S\in(X\times\{0,1\})^N\).  Theorem 10 argues about a “different entry” of
that fixed-size input.  The full text does not state or prove insertion/deletion
privacy between lengths \(m\) and \(m+1\) for `OPTPrivateLearner`.

Verdict: **substitution adjacency only for the theorem as used**.  The word
“entry” is not reinterpreted as add/remove merely because an internal score
definition discusses adding an element.

### Algorithm domain and sample-size quantifiers

Algorithm 2 fixes

\[
t=\max\left\{n_{PM}(d,1/3,\beta,\varepsilon,\delta),
 O\!\left(\varepsilon^{-1}\log\frac{4n_{PM}}{\beta\varepsilon\delta}
 \right)\right\}
\]

and requires the exact typed input length

\[
N=t\,\frac{48}{\alpha}
 \left(10\log\frac{48e}{\alpha}+\log\frac5\beta\right).
\]

It then randomly partitions the input into exactly \(t\) subsets, computes one
summary per subset, runs `PrivateMedian`, and runs the choosing mechanism.
Theorem 11 is worded “given labeled dataset with size \(N\ge O(\cdots)\),” but
the proof supplies no one-map wrapper for arbitrary excess lengths and no
cross-length privacy argument.  Thus the theorem can at most be read as a
length-indexed existence claim.  A family \(\{A_m\}\), each private within
\((X\times\{0,1\})^m\), does not imply privacy of the disjoint union map
\(A(S)=A_{|S|}(S)\) across an add/remove edge.

- same algorithm for every \(m\ge0\): **not established**;
- empty input: **not defined by Algorithm 2**;
- \(0<m<N\): **not defined by Algorithm 2's displayed construction**;
- accuracy for every \(m\ge m_0\) under one fixed map: **not established**;
- accuracy at a configured sufficient length: **stated/proved**;
- properness: Theorem 11 / Algorithm 2 is generally **improper**.

### Displayed sample dependence

For VC dimension one and Littlestone dimension \(d\), Theorem 11 gives, up to
an absolute hidden constant,

\[
N \le
O\!\left(
 \frac{\log^*d\,\log^2\!\bigl(\frac{\log^*d}
 {\varepsilon\beta\delta}\bigr)}{\varepsilon}
 \frac{48}{\alpha}
 \left(10\log\frac{48e}{\alpha}+\log\frac5\beta\right)
\right).
\]

All five parameters \(d,\alpha,\beta,\varepsilon,\delta\) occur explicitly.
For thresholds on an ordered domain of size \(N_{dom}\),
\(d=\Theta(\log N_{dom})\), so \(\log^*d=\log^*N_{dom}+O(1)\).
The theorem accepts every \(\delta\in(0,1)\); therefore a positive sequence
\(\delta_k\downarrow0\), including \(2^{-k^2}\), is syntactically admissible.
This does not repair the adjacency or all-length gaps.

## 2. Incorporated threshold/private-median primitive

- **Title:** *Optimal Differentially Private Learning of Thresholds and
  Quasi-Concave Optimization* (the arXiv title uses a stylized initial
  character).
- **Authors:** Edith Cohen, Xin Lyu, Jelani Nelson, Tamás Sarlós, Uri Stemmer.
- **Year / venue:** STOC 2023, pp. 472–482.
- **Primary full text:** <https://arxiv.org/pdf/2211.06387>.
- **DOI:** <https://doi.org/10.1145/3564246.3585148>.
- **Relevant results:** Definition 1.1; Theorems 2.1, 3.7, 3.8, and 3.9;
  Algorithm 5.  Yan cites this work as Theorem 9 (`PrivateMedian`).

Cohen et al. explicitly analyze add/remove pairs: their simulator input is
\(D,D'=D\cup\{x\}\), Lemma 3.4 uses the same pair, and Definition 1.1 is on
\(X^*\).  This is genuine add/remove evidence for their RSC/TreeLog privacy
analysis, not for every outer algorithm that calls the primitive.

However, the threshold PAC statement, Theorem 3.9, says there is **a sample
size** \(n\) and a map
\(A:(X\times\{0,1\})^n\to X\).  It does not state that one threshold-learning
map is defined on all finite lengths, including zero, and is accurate at every
\(m\ge n\).  Algorithm 5's utility theorem requires enough records to remove
slices of sizes controlled by a trimming parameter; its code does not specify
valid behavior on an empty or undersized input.  The reduction from interior
point to threshold PAC learning is invoked as a known connection rather than
spelled out as an all-length wrapper.

Most importantly, add/remove privacy of `PrivateMedian` does not imply
add/remove privacy of Yan's outer random-partition plus choosing-mechanism
learner.  The latter's cross-length distribution and partition coupling are
new obligations, absent from Theorem 10.

## 3. Frozen conversion attempts

### Direct algorithm-level proof

The proof stops before its first inequality: on neighboring inputs of lengths
\(m\) and \(m+1\), Algorithm 2 is not a single displayed map on both inputs.
Its exact \(N=tq\) input type and fixed partition are part of the mechanism.
No source theorem compares the two output laws.  Proving such a coupling would
be a new privacy proof, not an application of Theorem 10.

### Fixed-cap public-dummy padding

With a public cap \(M\), replacing one dummy by one real record can turn an
add/remove change into one fixed-length substitution, so the adjacency half of
this route is plausible.  The accuracy half fails the frozen gate: the padded
sample contains deterministic dummy records and is not \(m\) i.i.d. draws from
the block-conditional distribution assumed by Theorem 11.  There is also no
target-independent labeled dummy that is guaranteed harmless for every finite
threshold.  The source provides no padded non-i.i.d. accuracy theorem.

No padding repair is certified.

## 4. Audit conclusion

The source chain supplies strong fixed-length approximate-private learning
results and an add/remove-private internal median/IPP lineage.  It does **not**
supply the exact object required by the frozen correction protocol: one
threshold PAC mechanism on all finite input lengths, add/remove private across
neighboring lengths, defined on empty/small inputs, and accurate for every
\(m\ge m_0\).  The missing quantifier is fatal; it is not filled by convention,
by a `sample complexity` phrase, or by the privacy of an internal primitive.

