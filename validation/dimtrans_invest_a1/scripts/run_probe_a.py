"""Run the immutable Probe A mass batch and emit diagnostics only."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

from probe_a import frozen_masses, solve_primal


BENCHMARK = 1.0 / 7.0


def _public_record(label, p, result):
    return {
        "family": label,
        "mass": [float(x) for x in p],
        "solver": result["solver"],
        "status": result["status"],
        "value": result["value"],
        "gap": result["value"] - BENCHMARK,
        "simplex_residual": result["simplex_residual"],
        "psd_residual": result["psd_residual"],
        "mass_residual": result["mass_residual"],
        "support_size": result["support_size"],
    }


def run(limit=None):
    masses = frozen_masses()
    if limit is not None:
        masses = masses[:limit]
    records = []
    candidate_indices = []
    for index, (label, p) in enumerate(masses):
        primary = solve_primal(p, "CLARABEL")
        records.append(_public_record(label, p, primary))
        if (
            primary["status"] in {"optimal", "optimal_inaccurate"}
            and primary["simplex_residual"] <= 1e-8
            and primary["psd_residual"] <= 1e-8
            and primary["value"] >= BENCHMARK + 2e-7
        ):
            candidate_indices.append(index)

    # SCS is run only on the frozen numerical candidates; it cannot create a
    # candidate that the primary pass did not locate.
    secondary = []
    for index in candidate_indices:
        label, p = masses[index]
        secondary.append(_public_record(label, p, solve_primal(p, "SCS")))

    ordered = sorted(records, key=lambda row: (-row["value"], row["mass"]))
    statuses = {}
    for row in records:
        statuses[row["status"]] = statuses.get(row["status"], 0) + 1
    return {
        "probe": "A",
        "dimension": 3,
        "denominator": 4,
        "legal_count_count": 35,
        "frozen_mass_count": len(frozen_masses()),
        "executed_mass_count": len(masses),
        "benchmark": BENCHMARK,
        "primary_solver": "CLARABEL",
        "primary_failures": sum(
            r["status"] not in {"optimal", "optimal_inaccurate"} for r in records
        ),
        "primary_status_counts": statuses,
        "primary_gate_failures": sum(
            r["status"] not in {"optimal", "optimal_inaccurate"}
            or r["simplex_residual"] > 1e-8
            or r["psd_residual"] > 1e-8
            or r["mass_residual"] > 1e-8
            for r in records
        ),
        "maximum_simplex_residual": max(r["simplex_residual"] for r in records),
        "maximum_psd_residual": max(r["psd_residual"] for r in records),
        "maximum_mass_residual": max(r["mass_residual"] for r in records),
        "numerical_candidate_count": len(candidate_indices),
        "rational_reconstruction_slots_used": 0,
        "rational_certificate_count": 0,
        "top_records": ordered[:20],
        "all_primary_records": records,
        "secondary_records": secondary,
        "evidence_rule": "non-hit is not an upper theorem; floating candidates require exact certificates",
    }


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--no-write", action="store_true")
    parser.add_argument("--limit", type=int)
    parser.add_argument("--output", default="validation/dimtrans_invest_a1/output/probe_a.json")
    args = parser.parse_args(argv)
    result = run(args.limit)
    print(json.dumps(result, indent=2, sort_keys=True))
    if not args.no_write:
        path = Path(args.output)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
