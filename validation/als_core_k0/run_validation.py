"""Execute only the preregistered ALS-CORE-K0 CPU grids."""

from __future__ import annotations

import csv
import math
import platform
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

from als_core import run_trajectory


ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "outputs"


def primary_widths(r: int) -> list[int]:
    values = [r]
    values.extend(
        max(r, math.ceil(multiplier * r * math.log(r)))
        for multiplier in (0.75, 1.0, 1.5, 2.0)
    )
    return sorted(set(values))


def configs():
    for r in (2, 3, 4, 6, 8, 10):
        for k in primary_widths(r):
            for seed in range(8):
                yield "primary", "random", r, r**3, k, seed, 30, 1e-6
    for r in (2, 3, 4, 6, 8):
        for k in (r * r - 1, r * r):
            for seed in range(4):
                yield "quadratic_sanity", "random", r, r**3, k, seed, 3, 1e-8
    for r in (2, 3, 4, 6, 8, 10):
        for k in primary_widths(r):
            for seed in range(8):
                yield "orthogonal_proxy", "orthogonal", r, r, k, seed, 30, 1e-8


def quantile(values: list[float], probability: float) -> float:
    if not values:
        return float("nan")
    return float(np.quantile(np.asarray(values), probability))


def main() -> int:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    trajectory_rows = []
    terminal_rows = []
    config_list = list(configs())
    for index, (suite, model, r, n, k, seed, cap, epsilon) in enumerate(
        config_list, start=1
    ):
        result = run_trajectory(
            model=model,
            r=r,
            n=n,
            k=k,
            seed=seed,
            max_sweeps=cap,
            epsilon=epsilon,
        )
        for row in result["rows"]:
            enriched = dict(row)
            enriched.update(
                {
                    "suite": suite,
                    "epsilon": epsilon,
                    "sweep_cap": cap,
                    "terminal_status": result["status"],
                    "success_sweep": result["success_sweep"],
                }
            )
            trajectory_rows.append(enriched)
        last = dict(result["rows"][-1])
        last.update(
            {
                "suite": suite,
                "epsilon": epsilon,
                "sweep_cap": cap,
                "terminal_status": result["status"],
                "success_sweep": result["success_sweep"],
                "ever_would_source_stop": any(
                    bool(row["would_source_stop"]) for row in result["rows"]
                ),
            }
        )
        terminal_rows.append(last)
        if index % 25 == 0 or index == len(config_list):
            print(f"completed {index}/{len(config_list)}")

    trajectory_fields = sorted({key for row in trajectory_rows for key in row})
    with (OUTPUT / "trajectories.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=trajectory_fields)
        writer.writeheader()
        writer.writerows(trajectory_rows)

    terminal_fields = sorted({key for row in terminal_rows for key in row})
    with (OUTPUT / "terminal_runs.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=terminal_fields)
        writer.writeheader()
        writer.writerows(terminal_rows)

    groups = defaultdict(list)
    for row in terminal_rows:
        key = (row["suite"], row["model"], row["r"], row["n"], row["k"])
        groups[key].append(row)
    aggregates = []
    for (suite, model, r, n, k), rows in sorted(groups.items()):
        numerical = sum(
            row["terminal_status"] in ("SINGULAR_UPDATE", "NONFINITE") for row in rows
        )
        successes = [row for row in rows if row["terminal_status"] == "SUCCESS"]
        valid_losses = [
            float(row["relative_loss"])
            for row in rows
            if row["terminal_status"] not in ("SINGULAR_UPDATE", "NONFINITE")
        ]
        success_sweeps = [float(row["success_sweep"]) for row in successes]
        aggregates.append(
            {
                "suite": suite,
                "model": model,
                "r": r,
                "n": n,
                "k": k,
                "k_over_r": k / r,
                "k_over_rlogr": k / (r * math.log(r)),
                "runs": len(rows),
                "successes": len(successes),
                "success_fraction": len(successes) / len(rows),
                "numerical_failures": numerical,
                "final_loss_min": min(valid_losses) if valid_losses else float("nan"),
                "final_loss_q25": quantile(valid_losses, 0.25),
                "final_loss_median": quantile(valid_losses, 0.5),
                "final_loss_q75": quantile(valid_losses, 0.75),
                "final_loss_max": max(valid_losses) if valid_losses else float("nan"),
                "success_sweep_median": quantile(success_sweeps, 0.5),
                "source_stop_fraction": sum(
                    bool(row["ever_would_source_stop"]) for row in rows
                )
                / len(rows),
            }
        )

    aggregate_fields = list(aggregates[0])
    with (OUTPUT / "aggregate.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=aggregate_fields)
        writer.writeheader()
        writer.writerows(aggregates)

    lines = [
        "# ALS-CORE-K0 preregistered CPU aggregate",
        "",
        f"Python: `{sys.version.split()[0]}`; NumPy: `{np.__version__}`; platform: `{platform.platform()}`.",
        "",
        "All values are floating-point falsification/proof-discovery evidence, not theorem certificates.",
        "",
        "| suite | r | n | k | k/(r log r) | success | numeric failures | median final loss | median success sweep |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for row in aggregates:
        lines.append(
            "| {suite} | {r} | {n} | {k} | {ratio:.3f} | {successes}/{runs} | {failures} | {loss:.3e} | {sweep} |".format(
                suite=row["suite"],
                r=row["r"],
                n=row["n"],
                k=row["k"],
                ratio=row["k_over_rlogr"],
                successes=row["successes"],
                runs=row["runs"],
                failures=row["numerical_failures"],
                loss=row["final_loss_median"],
                sweep=(
                    "NA"
                    if math.isnan(row["success_sweep_median"])
                    else f"{row['success_sweep_median']:.1f}"
                ),
            )
        )
    (OUTPUT / "aggregate.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
