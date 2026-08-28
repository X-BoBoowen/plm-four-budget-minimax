# TB-1 Frozen Search Protocol

**Freeze time:** `2026-08-10T21:41:26.3418049+08:00`  
**Observation state:** `ZERO TB-1 QUERIES EXECUTED; ZERO NEW FULL TEXTS OPENED`  
**Status:** `FROZEN BEFORE FIRST EXTERNAL QUERY`

## Search hosts and date

Every discovery query uses the date window `2023-08-10..2026-08-10` and is
restricted to the allowed official hosts (`openreview.net`,
`proceedings.neurips.cc`, `proceedings.mlr.press`, `jmlr.org`) when the search
engine supports host filters. Search results outside allowed venues/accepted
status can be retained only as forward-collision leads.

## Discovery batches and exact semantic queries

Execute batches and queries in the written order. There are 12 batches and 36
queries.

### B01 — Optimization: restrictive assumptions

1. `deep learning optimization theorem "restrictive assumption" convergence`
2. `neural network training theorem "strong assumption" gradient descent`
3. `training dynamics theorem assumption restrictive global convergence`

### B02 — Optimization: necessity/failure

1. `deep learning optimization theorem failure without assumption`
2. `neural network gradient descent assumption necessary counterexample theorem`
3. `training dynamics necessity lower bound assumption theorem`

### B03 — Optimization: boundary/tightness

1. `neural network optimization upper lower boundary theorem assumption`
2. `deep learning training sharp regime transition theorem`
3. `gradient descent neural networks matching lower bound assumption`

### B04 — Representation/attention/ICL/MoE: restrictive assumptions

1. `transformer theory theorem "restrictive assumption" attention`
2. `in-context learning theorem "strong assumption"`
3. `mixture of experts theory theorem assumption restrictive`

### B05 — Representation/attention/ICL/MoE: necessity/failure

1. `transformer theorem failure without assumption counterexample`
2. `in-context learning assumption necessary impossibility theorem`
3. `representation learning theorem necessity of assumption attention`

### B06 — Representation/attention/ICL/MoE: boundary/tightness

1. `attention theorem upper lower boundary assumption`
2. `in-context learning matching lower bound theorem assumption`
3. `foundation model theory sharp regime transition theorem`

### B07 — Generative models: restrictive assumptions

1. `diffusion model theorem "restrictive assumption" convergence`
2. `flow matching theorem "strong assumption" theory`
3. `energy based model theorem assumption restrictive learning`

### B08 — Generative models: necessity/failure

1. `diffusion theorem failure without assumption counterexample`
2. `flow model assumption necessary impossibility theorem`
3. `score based generative model necessity lower bound assumption`

### B09 — Generative models: boundary/tightness

1. `diffusion model matching upper lower bound theorem assumption`
2. `flow matching sharp regime transition theorem`
3. `generative model theorem boundary positive impossible regimes`

### B10 — Sequential/RL/adaptation: restrictive assumptions

1. `reinforcement learning theorem "restrictive assumption" modern machine learning`
2. `online learning theorem "strong assumption" adaptation`
3. `test time adaptation theorem assumption restrictive`

### B11 — Sequential/RL/adaptation: necessity/failure

1. `reinforcement learning theorem failure without assumption counterexample`
2. `online learning assumption necessary impossibility theorem adaptation`
3. `sequential decision theorem necessity lower bound assumption`

### B12 — Sequential/RL/adaptation: boundary/tightness

1. `reinforcement learning matching upper lower boundary theorem assumption`
2. `online adaptation sharp regime transition theorem`
3. `sequential decision theorem boundary positive impossible regimes modern ML`

## Mechanically instantiated collision queries

For each provisional complete Source Object, run exactly one batch with at most
four queries by literal substitution from the extracted primary source. No new
synonym may be added:

1. `"{EXACT_PAPER_TITLE}" "{EXACT_ASSUMPTION_PHRASE}"`
2. `"{EXACT_ASSUMPTION_PHRASE}" "{EXACT_CONCLUSION_PHRASE}" theorem`
3. `"{EXACT_THEOREM_TOPIC_PHRASE}" without "{EXACT_ASSUMPTION_PHRASE}"`
4. `"{EXACT_THEOREM_TOPIC_PHRASE}" necessity counterexample "{EXACT_ASSUMPTION_PHRASE}"`

Substitutions are copied verbatim from Source Object fields 2, 3, and 5. A
field longer than 12 words is truncated to its first 12 consecutive words;
this is mechanical and cannot select more favorable words.

## Result and syntax rules

- Retain at most the first two potentially eligible unique results per query,
  subject to the global lead cap and discovery-order deduplication.
- A search snippet can only trigger title/abstract triage.
- Full-text opening requires an allowed venue page or verified accepted status.
- If a query fails syntactically, retry once after removing quote characters
  only. No term, host, date, or order change is permitted, and both attempts
  count as one exact query and one batch position.
- Network/page failure is logged and does not authorize a replacement query.

## Amendment and hash rule

No query family, query string, template, order, host, date, retention rule, or
syntax rule may change after the first query. Only a transparent encoding fix
with identical visible terms is legal. File SHA-256 is recorded in
`DECISION_LOG.md` before search.

