# F2 probe protocol

Status: frozen before execution. Runtime ceiling: 180 seconds, CPU only.

Primary route: propagate exact point trajectories and analytically certified
rational boxes through the smallest guarded maps; define a prefix access
signature from feasibility of strict activation.  Do not infer a continuum from
the point checks.

Falsifiers:

1. access signature equal, terminal risk unequal;
2. access signature unequal, dataset prediction equal;
3. dead neuron revived solely through bias/residual coupling;
4. output-layer update changes later access;
5. access reaches an active cell but does not imply a zero-loss basin.

Tests precede code and include the common active/dead/equality and numeric-
consistency checks.  Coverage cases are `(1,1,2,1)` with a nonzero-bias dead
box, `(1,2,3,2)` with identical and split neurons, and `(2,3,4,2)` with
separable/nonseparable labels, all relevant permutations and certified LR
boundaries.  A positive-measure result needs symbolic strict inequalities or a
full-dimensional rational box certificate.

