"""Run the frozen exact rational d=4 orbit grid for Probe B."""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path

from probe_b import exact_envelope


def frac(value):
    return f"{value.numerator}/{value.denominator}"


def k0_mass(n):
    return Fraction(2 * (5 * n + 4), 5 * n * n * (n + 1))


def public(result, source):
    return {
        "source": source,
        "d": result["d"],
        "n": result["n"],
        "a": frac(result["a"]),
        "b": frac(result["b"]),
        "theta": frac(result["theta"]),
        "u": frac(result["u"]),
        "v": frac(result["v"]),
        "trace": frac(result["trace"]),
        "value": frac(result["value"]),
        "value_float": result["value_float"],
        "benchmark": frac(Fraction(1, 2 * result["n"] - 1)),
        "gap": frac(result["value"] - Fraction(1, 2 * result["n"] - 1)),
        "active_s": list(result["active_s"]),
        "breakpoint_count": result["breakpoint_count"],
    }


def run(n_max=40):
    records = []
    best_by_n = []
    diagnostics = []
    for n in range(4, n_max + 1):
        cells = []
        for j in range(1, 16 * n):
            result = exact_envelope(4, n, Fraction(j, 64 * n))
            cells.append(result)
            records.append(result)
        best = max(cells, key=lambda r: (r["value"], -r["a"], tuple(-s for s in r["active_s"])))
        best_by_n.append(public(best, "primary_grid_best"))
        diagnostics.append(public(exact_envelope(4, n, k0_mass(n)), "k0_continuation"))

    tuples = {}
    for row in best_by_n:
        key = tuple(row["active_s"])
        tuples.setdefault(str(key), []).append(row["n"])

    # Apply the frozen promotion priority literally: longest consecutive
    # active-orbit tuple first.  The winner is reported only as a finite-grid
    # formula candidate, never as a continuum theorem.
    ranked = []
    for key, ns in tuples.items():
        start = previous = ns[0]
        ranges = []
        for value in ns[1:]:
            if value == previous + 1:
                previous = value
            else:
                ranges.append((start, previous))
                start = previous = value
        ranges.append((start, previous))
        longest = max(ranges, key=lambda pair: (pair[1] - pair[0] + 1, -pair[0]))
        ranked.append((longest[1] - longest[0] + 1, -longest[0], key, longest))
    promoted = max(ranked) if ranked else None
    promoted_formula = None
    if promoted is not None:
        _, _, key, (start, end) = promoted
        rows = [row for row in best_by_n if start <= row["n"] <= end and str(tuple(row["active_s"])) == key]
        if rows and all(row["a"] == f"1/{8 * row['n']}" for row in rows):
            form = "a=1/(8n), active s=(0,1), value=1/(2n-1)"
        else:
            form = "finite-grid active tuple " + key
        promoted_formula = {
            "status": "EXACT ON FROZEN FINITE GRID ONLY",
            "n_range": [start, end],
            "active_s": list(rows[0]["active_s"]) if rows else [],
            "formula": form,
            "continuity_with_k0_at_4": start <= 4 <= end,
            "strict_high_side_signal": any(row["gap"] != "0/1" for row in rows),
        }

    return {
        "probe": "B",
        "primary_dimension": 4,
        "n_range": [4, n_max],
        "grid_rule": "a=j/(16dn), d=4, 1<=j<16n",
        "exact_grid_cell_count": len(records),
        "general_loss": "u(d*h_min-s^2)/(d*n^2)+v(d+1)(s-d*n*a)^2/(d*n^2)",
        "h_min": "s=qd+r -> r(q+1)^2+(d-r)q^2",
        "best_by_n": best_by_n,
        "k0_diagnostics": diagnostics,
        "best_active_tuple_occurrences": tuples,
        "optional_ratio_gate_evaluated": False,
        "optional_ratio_records": [],
        "formula_structures_promoted": 1 if promoted_formula else 0,
        "promoted_formula": promoted_formula,
        "evidence_rule": "finite exact grid and exact line envelopes; no continuum theorem",
    }


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--no-write", action="store_true")
    parser.add_argument("--n-max", type=int, default=40)
    parser.add_argument("--output", default="validation/dimtrans_invest_a1/output/probe_b.json")
    args = parser.parse_args(argv)
    result = run(args.n_max)
    print(json.dumps(result, indent=2, sort_keys=True))
    if not args.no_write:
        path = Path(args.output)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
