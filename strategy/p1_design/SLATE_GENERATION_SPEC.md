# Simultaneous Slate Generation Specification

## Required state transition

`frozen parent -> preallocated IDs -> capped batch generation -> simultaneous byte freeze/hash -> fatal screen -> unique selection -> one child -> eligibility audit`

No state may be skipped or revisited. The future phase must maintain a machine-readable or plain-text manifest for each transition.

## 1. Parent freeze

Descriptor generation starts only after the parent Object passes the future exactness and early historical/access/type screens. Record parent ID, path, SHA-256, freeze time, and exact inherited interface. Parent bytes cannot change during the slate.

## 2. Preallocated generation charter

Before any descriptor content exists, freeze and hash a charter containing:

- parent ID/hash;
- selected design `K=3` hard cap;
- exactly three reserved IDs `D01`, `D02`, `D03` (unused IDs remain permanently unused);
- one common generation instruction and the exact 24-field schema;
- forbidden content;
- genuine-distinctness test;
- early-stop conditions;
- generation time/file/word/source caps;
- a statement that no screening or selection verdict may be observed or produced until batch seal.

No ID is assigned based on perceived quality. Generation order is administrative only.

## 3. Sequential AI, logically simultaneous batch

Wall-clock sequential authorship is unavoidable, so simultaneity is defined as **outcome independence**:

1. generate descriptors under one frozen charter;
2. seal each completed file without evaluating it;
3. do not expose fatal-screen or selector outputs to the generation context;
4. do not revise an earlier descriptor after seeing a later one;
5. do not generate a later descriptor in response to an earlier descriptor's weakness, predicted gate result, or expected selection result;
6. after generation stops, hash all actual descriptor bytes and the ordered manifest in one batch-seal event;
7. only then begin fatal screening.

The batch manifest lists all three reserved IDs, marking absent ones `UNUSED AT GENERATION — NO FILL RIGHT`, and all actual file hashes. The batch hash uses the same sorted-row convention as the design protocol. A batch is invalid if any descriptor timestamp or content change follows the batch seal.

## 4. Genuine distinctness during generation

Two descriptors are genuinely distinct only if all three differ materially:

1. **dependency position:** they test different edges in the parent decision graph;
2. **mechanism:** the causal/mathematical obstruction or implication is not the same object with renamed terms;
3. **decision effect:** their truth and false/inconclusive outcomes allocate effort differently.

Changing constants, dimension values, assumptions, a special case, wording, theorem direction, or probe-type label is not distinctness. If no additional genuinely distinct descriptor can be stated without violating inheritance or content rules, generation stops early. This is not a failure and does not trigger a fill.

## 5. Generation kills and early stops

Before batch seal, only syntactic completion and prohibited-content checks may operate. An entry that cannot fill exactly 24 fields, leaks forbidden research content, or is a synonym under the three-axis test is recorded under its preallocated ID as `FAILED AT GENERATION — ZERO CREDIT`. It is not replaced. Scientific fatal gates wait until after seal.

Legal early-stop reasons are:

- `NO FIRST GENUINELY DISTINCT DESCRIPTOR`;
- `NO ADDITIONAL GENUINELY DISTINCT DESCRIPTOR`;
- `GENERATION TIME/ARTIFACT CAP REACHED`;
- `ALL REMAINING RESERVED IDS WOULD VIOLATE THE FROZEN CHARTER`.

An early stop cannot cite expected selection, proof ease, novelty, paper value, or the failure of a prior descriptor.

## 6. Post-seal screen and selection

Every sealed descriptor receives Layer-1 fatal screening independently. No card is edited to pass. Only survivors enter the fixed lexicographic selection. If there is no survivor or no unique lexicographic maximum, the parent receives `NO SELECTABLE UNCERTAINTY — PARK WITHOUT CREDIT`.

## 7. One child and eligibility

Exactly one selected descriptor may create one child record. The child cites parent, descriptor, and batch hashes and may only perform exact elaboration already authorized by the 24 fields. It then receives at most one S3-P2 eligibility audit. A material elaboration need, failed child audit, or `NO LEGAL PROBE TYPE` closes/parks the parent with zero credit. No nonselected descriptor becomes a child.

## 8. No fill and zero-credit rules

- No descriptor may be added after batch seal.
- No descriptor may be added because another is killed, screened out, nonselected, child-failed, or eligibility-failed.
- Nonselected descriptors are preserved verbatim with `NOT SELECTED — ZERO CREDIT — NO SAME-PARENT REUSE IN THIS PHASE`.
- A nonselected descriptor is not a falsified theorem or killed scientific claim.
- Selection confers no truth, novelty, paper-floor, or research-allocation credit.
