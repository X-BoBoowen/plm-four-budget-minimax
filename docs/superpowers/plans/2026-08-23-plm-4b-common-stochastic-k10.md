> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

# PLM-4B Common-Stochastic K10 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use
> `superpowers:subagent-driven-development` (recommended) or
> `superpowers:executing-plans` to implement this plan task-by-task. Steps use
> checkbox (`- [ ]`) syntax for tracking.

**Goal:** Decide the single frozen native exact-variance M1/Q1
`(s wedge t)^2` lower kernel and terminate in exactly one pre-registered state.

**Architecture:** Keep the analytic proof in focused Markdown certificates.
Use one exact-rational checker for the forward identities and one separately
implemented raw-law falsifier. Run source and reviewer audits only after the
mathematical gates pass, then update global ledgers with `PROJECT_STATE.md`
last.

**Tech Stack:** Markdown, Python 3.11 standard library (`fractions`,
`unittest`), PowerShell SHA-256 checks, primary-source HTML/PDF records.

**Spec:** `<WINDOWS_USER_PROFILE>/.codex/attachments/85bb81b1-caa6-4052-a7c8-d4c20552e5a1/pasted-text.txt`

## Global Constraints

- The seven files under `strategy/plm_4b_common_stochastic_k10/` are frozen
  at `2026-08-23T21:59:00.7059335+08:00` and must remain byte-identical.
- Use only the frozen family, exponent 64, one primary route and one falsifier.
- Formal progress remains `75%` pending PI acceptance.
- Do not modify Candidate-C0, master, lower appendix, bibliography or any
  K3-R1/K5/K6/K7/K8/K9 artifact.
- Do not execute `M` headline assembly, manuscript work or a replacement
  construction.
- All program code follows strict test-first RED/GREEN cycles.
- `PROJECT_STATE.md` is the final file written; subsequent checks are read-only.

---

### Task 1: Authority and protocol freeze

**Files:**
- Modify: `DECISION_LOG.md`
- Create: `strategy/plm_4b_common_stochastic_k10/*.md`

**Interfaces:**
- Consumes: controlling K9/K8/K7/K6/K5/K3-R1/Q1/M1 hashes.
- Produces: seven immutable K10 rules and ordered SHA-256 manifest.

- [ ] **Step 1:** Hash every named authority and stop on a mismatch.
- [ ] **Step 2:** Append the exact K9 acceptance and `75%` milestone.
- [ ] **Step 3:** Create the seven protocol files before K10 observation.
- [ ] **Step 4:** Hash the ordered rows
  `filename<TAB>SHA256<LF>` and append the bundle digest to the decision log.
- [ ] **Step 5:** Rehash all seven files and verify zero changes.

### Task 2: Test-first exact identity checker

**Files:**
- Create: `validation/plm_4b_common_stochastic_k10/tests/test_verify_exact_identities.py`
- Create after RED: `validation/plm_4b_common_stochastic_k10/verify_exact_identities.py`
- Create: `validation/plm_4b_common_stochastic_k10/outputs/RED.txt`
- Create: `validation/plm_4b_common_stochastic_k10/outputs/GREEN.txt`

**Interfaces:**
- Consumes: frozen `B0,v0,s,t,n` rational fixtures.
- Produces: `make_fixture`, `treatment_probabilities`, `raw_mass`,
  `common_reference`, `likelihood_energy`, `direct_raw_gram`,
  `stochastic_budget_bounds`, `closure_branch`, and `audit_fixture`.

- [ ] **Step 1: Write failing behavioral tests.**

```python
def test_common_reference_rejects_wrong_delta():
    fx = make_fixture(B0=3, v0=1, s=1, t=1, n=16,
                      delta_multiplier=2)
    assert not audit_fixture(fx)["common_reference"]

def test_g1_and_independent_g2_agree():
    fx = make_fixture(B0=3, v0=1, s=1, t=1, n=16)
    for label in (0, 1):
        assert direct_raw_gram(fx, label, True, 1) == likelihood_energy(fx, label)

def test_dual_budget_uses_minimum_budget():
    fx = make_fixture(B0=3, v0=1, s=1, t=Fraction(1, 8), n=4096)
    report = stochastic_budget_bounds(fx)
    assert report["outcome"] and report["propensity"]
```

- [ ] **Step 2: Verify RED.**

Run:
`py -3.11 -B -m unittest discover -s validation/plm_4b_common_stochastic_k10/tests -v`

Expected: import failure because `verify_exact_identities` does not exist.

- [ ] **Step 3: Implement the minimum exact checker.**

Use `Fraction`; require square-rational `v0`; build the two labels directly;
compute alpha/xi from treatment probabilities; compute G1 and G2 through
separate functions; return named Boolean constraints from `audit_fixture`.

- [ ] **Step 4: Verify GREEN.**

Run the same command and require every test to pass with exit code zero.

- [ ] **Step 5: Mutation check.**

Confirm tests reject wrong `Delta`, wrong coordinate pairing, a label-dependent
public class, insufficient exponent and an all-`n` branch gap.

### Task 3: Test-first independent hostile falsifier

**Files:**
- Create: `validation/plm_4b_common_stochastic_k10/tests/test_falsifier_raw_laws.py`
- Create after RED: `validation/plm_4b_common_stochastic_k10/falsifier_raw_laws.py`
- Create: `validation/plm_4b_common_stochastic_k10/TEST_LEDGER.md`

**Interfaces:**
- Consumes: only original treatment/outcome conditionals and public class
  descriptions; it must not import the forward checker.
- Produces: `run_falsifier(...) -> dict` with each named constraint, exact and
  heuristic sections, and `first_failure`.

- [ ] **Step 1:** Add tests for central, `s=0`, `t=0`, imbalanced budgets,
  `n=1,15,16`, near-boundary variance fixtures and deliberate corruptions.
- [ ] **Step 2:** Run the full suite and observe the expected missing-module RED.
- [ ] **Step 3:** Implement raw-law reconstruction, exact constraint checks and
  a separately labelled public-dictionary correlation attack.
- [ ] **Step 4:** Run all tests plus both standalone programs; require exit zero.
- [ ] **Step 5:** Record the two RED cycles and final counts in the test ledger.

### Task 4: Analytic theorem certificates

**Files:**
- Create: all sixteen files in `theory/plm_4b_common_stochastic_k10/`.

**Interfaces:**
- Consumes: frozen parameterization plus the certified K6 native-`q` theorem.
- Produces: a gate-by-gate analytic derivation and exactly one scoped result.

- [ ] **Step 1:** Prove channel positivity, mean, equal variance, PLM and all envelopes.
- [ ] **Step 2:** Prove exact truth membership and both Massart/all-radius budgets.
- [ ] **Step 3:** Prove finite Borel M1 and public-information boundaries.
- [ ] **Step 4:** Expand six masses and prove the common reference atom by atom.
- [ ] **Step 5:** Derive G1 centering/energies and independent G2 raw blocks.
- [ ] **Step 6:** Prove the finite-mixture identity, exponent-64 divergence and Le Cam bound.
- [ ] **Step 7:** Close `w=0`, small `n` and small `w` using native `q` only.
- [ ] **Step 8:** Audit all eighteen gates and select the corresponding frozen terminal.

### Task 5: Post-signal lineage and three-review package

**Files:**
- Create: four files in `literature/plm_4b_common_stochastic_k10/`.
- Create: the three named K10 review files under `review/`.

**Interfaces:**
- Consumes: completed mathematical gate result and bounded primary sources.
- Produces: exact-field attribution/collision disposition and three reviews
  sharing one fact base, with a cross-review synthesis in the Reviewer-2 file.

- [ ] **Step 1:** Inspect Gu (2026) Proposition 2.3, Gu et al. Theorem A.1,
  their named sparse/mixed-bias ancestors and the existing K8 lineage.
- [ ] **Step 2:** Compare target, loss, sample size, variance, public class,
  M1, quantifiers, budgets and all-`n` fields.
- [ ] **Step 3:** Assign prior-art ownership without novelty from non-hit.
- [ ] **Step 4:** Write technical, attribution and hostile significance reviews.
- [ ] **Step 5:** Run the reviewer groundedness/non-invention checklist.

### Task 6: Ledgers, terminal state and final read-only verification

**Files:**
- Modify: `theory/THEOREM_LEDGER.md`
- Modify: `CLAIM_LEDGER.md`
- Modify: `DECISION_LOG.md`
- Modify last: `PROJECT_STATE.md`

**Interfaces:**
- Consumes: final terminal and hashes of every K10 artifact.
- Produces: one controlling state and one exact next PI decision request.

- [ ] **Step 1:** Append the scoped theorem/claim records and zero-credit boundaries.
- [ ] **Step 2:** Hash every new artifact and append the terminal record to the decision log.
- [ ] **Step 3:** Rehash every protected authority and stop on any mismatch.
- [ ] **Step 4:** Write the controlling project-state override last.
- [ ] **Step 5:** With bytecode/cache writes disabled, rerun the complete suite,
  both programs, required-file audit, protected hashes and last-write check.
- [ ] **Step 6:** Return the twenty required report sections and request only
  whether PI accepts the controlling K10 terminal.

## Self-review

- Spec coverage: every prompt section maps to Tasks 1--6.
- Placeholder scan: no `TBD`, deferred implementation or replacement route.
- Interface consistency: forward checker and falsifier are independent;
  `PROJECT_STATE.md` remains the last write; `w=s wedge t` is used everywhere.
- Git/worktree status: the project is not a Git repository, so execution is
  necessarily in the PI-designated shared directory; no branch operation is
  available or attempted.
