# R5-P01 Frozen Target

**Freeze time:** `2026-08-11T19:28:03.6178418+08:00`  
**Status:** `FROZEN BEFORE PROBE OBSERVATION`

## Immutable model

For integer position `t`, let

`PE(t)=(cos(2π a_j t/q_j), sin(2π a_j t/q_j))_{j=1}^m`,

where `m≥1`, `a_j∈Z`, and `q_j∈N`. Define

`Q = lcm_j q_j/gcd(|a_j|,q_j)`, with `gcd(0,q_j)=q_j`.

The retrieval model is a deterministic one-layer, one-head attention map.
Candidate keys are computed by a shared map from candidate content excluding
the binary payload and `PE(t)`; payload enters only the shared value map. The
query has fixed content. No absolute index, recurrence counter, or layer state
other than the displayed positional code is available.

## Immutable B1 theorem

For every legal frequency tuple and every integer `t`, `PE(t+Q)=PE(t)`. `Q` is
the least positive common period of the coordinate phases after reducing each
`a_j/q_j`.

## Immutable B2 theorem

At positions `p` and `p+Q`, put identical candidate key-content and opposite
binary payloads. Pair each sequence with the sequence obtained by swapping the
two payloads; the label is the payload at the earlier position. Every declared
model gives identical output on the pair and therefore has average 0--1 error
at least `1/2`.

Separately, for any `L≥2`, if the target pre-scale logit exceeds every
distractor pre-scale logit by at least `δ_L≥0`, then at scale `β≥0` its
attention mass is at least

`1 / (1 + (L-1) exp(-β δ_L))`.

## Theorem-drift prohibition

The result may not be repaired by adding unique content IDs, an index oracle,
non-periodic PE, multiple recurrent layers, or a different task. Failure of
either B1 or B2 kills this ID. Success certifies only this exact kernel; a paper
lift remains unproved.

## Resource cap

Exact rational tuples only; denominators at most 8; at most 4 frequencies;
enumerated phase states at most 65,536; one process under 120 seconds; no Monte
Carlo, GPU, optimizer, or web service.

