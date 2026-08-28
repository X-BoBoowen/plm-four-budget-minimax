# TB-1 Frozen Terminal Rules

**Freeze time:** `2026-08-10T21:41:26.3418049+08:00`  
**Observation state:** no TB-1 search result/full text observed.  
**Status:** `FROZEN`

Exactly one terminal is legal:

1. `TB-1 AUTHORITY OR FREEZE FAILURE — STOP`
2. `TB-1 COMPLETE — ZERO LEGAL SOURCE OBJECTS`
3. `TB-1 COMPLETE — ALL SOURCE OBJECTS KILLED`
4. `TB-1 COMPLETE — SURVIVORS EXIST BUT NULL CONTROLS`
5. `TB-1 COMPLETE — ONE THEOREM-BOUNDARY OBJECT ELIGIBLE FOR PROBE DESIGN`

## Terminal mapping

- Authority/hash conflict or failure to freeze before search -> terminal 1.
- No simultaneously frozen Source Object -> terminal 2.
- At least one object frozen and every object hits a first fatal gate ->
  terminal 3.
- One or more objects survive gates but none uniquely dominates null ->
  terminal 4.
- Exactly one object survives gates and uniquely dominates null -> terminal 5.

Terminal 5 authorizes no probe. It asserts no Idea, novelty, theorem truth,
proof feasibility, Program, abstract, or paper. Its only permitted next PI
request is whether to design a bounded positive/negative proof probe for the
unique survivor. For terminals 1–4, Q3/null controls and no new batch or search
may be requested automatically.

## Amendment rule

Terminals and mapping cannot change after freeze. Only append-only correction
of a byte-rendering defect is legal, with time and observation state. Hash is
recorded in `DECISION_LOG.md`.

