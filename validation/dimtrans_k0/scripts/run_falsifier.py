"""Run the frozen exact DIMTRANS-K0 replay and write one audit artifact."""

import json
import os
from pathlib import Path

from exact_family import floating_diagnostics, verify_candidate
from independent_replay import replay_directly


def _fraction_text(value):
    return str(value)


def output_enabled():
    return os.environ.get("DIMTRANS_NO_WRITE") != "1"


def main():
    records = []
    for n in range(4, 257):
        primary = verify_candidate(n)
        independent = replay_directly(n)
        exact_agreement = all(
            primary[key] == independent[key]
            for key in (
                "a",
                "b",
                "x1",
                "x2",
                "u",
                "v",
                "c",
                "trace_residual",
                "primal_a_residual",
                "primal_b_residual",
                "minimum_dual_residual",
                "active_orbits",
                "threshold_gap",
                "all_constraints",
            )
        )
        records.append(
            {
                "n": n,
                "a": _fraction_text(primary["a"]),
                "b": _fraction_text(primary["b"]),
                "x1": _fraction_text(primary["x1"]),
                "x2": _fraction_text(primary["x2"]),
                "u": _fraction_text(primary["u"]),
                "v": _fraction_text(primary["v"]),
                "c": _fraction_text(primary["c"]),
                "threshold_gap": _fraction_text(primary["threshold_gap"]),
                "active_orbits": list(primary["active_orbits"]),
                "trace_residual": _fraction_text(primary["trace_residual"]),
                "primal_a_residual": _fraction_text(primary["primal_a_residual"]),
                "primal_b_residual": _fraction_text(primary["primal_b_residual"]),
                "minimum_dual_residual": _fraction_text(primary["minimum_dual_residual"]),
                "all_constraints": primary["all_constraints"],
                "independent_exact_agreement": exact_agreement,
                "floating_diagnostics": floating_diagnostics(n),
            }
        )

    passed = all(
        row["all_constraints"] and row["independent_exact_agreement"] for row in records
    )
    artifact = {
        "arithmetic": "fractions.Fraction exact; floats diagnostic only",
        "candidate": "single promoted lowest-degree two-orbit formula",
        "range": [4, 256],
        "passed": passed,
        "record_count": len(records),
        "records": records,
    }
    output = Path(__file__).resolve().parents[1] / "output" / "exact_falsifier.json"
    if output_enabled():
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(artifact, indent=2), encoding="utf-8")
        mode = f"output={output}"
    else:
        mode = "no_write=true"
    print(f"passed={passed} records={len(records)} {mode}")
    for n in (4, 5, 6, 256):
        row = records[n - 4]
        print(
            f"n={n} c={row['c']} gap={row['threshold_gap']} "
            f"active={row['active_orbits']} min_residual={row['minimum_dual_residual']}"
        )


if __name__ == "__main__":
    main()
