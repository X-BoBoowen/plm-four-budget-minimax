# TB-1 Frozen Source-Acquisition Frame

**Freeze time:** `2026-08-10T21:41:26.3418049+08:00`  
**Observation state:** no TB-1 external query or full text observed.  
**Status:** `FROZEN`

## Date and venue frame

Eligible primary papers must have a publicly accessible full text and formal or
verified accepted status in the inclusive window
`2023-08-10` through `2026-08-10` at exactly one of:

- ICLR;
- NeurIPS;
- ICML;
- COLT;
- AISTATS;
- JMLR.

Allowed primary venue hosts are `openreview.net`, `proceedings.neurips.cc`,
`proceedings.mlr.press`, and `jmlr.org`. An arXiv copy may be the read version
only when an allowed official venue page verifies the same title/authors and
accepted status and the exact theorem version/date is recorded. Otherwise
arXiv is forward-collision evidence only and cannot supply the main source.

## Four permitted strata

1. deep-learning optimization/training dynamics;
2. representation, attention, ICL, MoE, or foundation-model theory;
3. diffusion, flow, energy-based, or other generative-model theory;
4. online learning, RL, adaptation, or sequential decision theory with a
   conclusion directly relevant to modern ML systems.

These are coverage strata, not slots or quotas. No stratum must produce an
object.

## Target semantics

Discovery seeks exact theorem statements with one source-local strong or
restrictive assumption and at least one of:

- source-author language identifying the condition as restrictive;
- an explicit question about necessity or failure without the condition;
- a positive/impossible regime boundary;
- a strong upper theorem without a matching necessity statement.

`open problem` is not a discovery term. Future-work prose, empirical anomaly,
proof bug, method name, historical project asset, and free conjectural
weakening are ineligible source primitives.

## Acquisition-order and duplicate controls

Discovery order is `B01` through `B12`; within a batch, query number then search
result order controls. Title/abstract duplicates are resolved by DOI, exact
venue identity, or normalized title, keeping the earlier result. Full texts are
opened in this order. The complete-object pre-freeze duplication rule is the
one frozen in `INTAKE_PROTOCOL.md`.

## What may not change

The date window, venues, hosts, strata, query families/strings, order, arXiv
rule, source cap, and duplicate rules cannot be amended after search. A page
syntax correction may only repair escaping, URL encoding, or unsupported quote
marks without adding or deleting a semantic term.

## Hash and amendment record

This file's SHA-256 is recorded in `DECISION_LOG.md` after the simultaneous
pre-search freeze. No amendment exists at freeze.

