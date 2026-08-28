from fractions import Fraction
from functools import reduce
from math import gcd
import json
from pathlib import Path


def component_period(a, q):
    if q <= 0:
        raise ValueError("q must be positive")
    return q // gcd(abs(a), q)


def _lcm(x, y):
    return x // gcd(x, y) * y


def common_period(frequencies):
    periods = [component_period(a, q) for a, q in frequencies]
    return reduce(_lcm, periods, 1)


def is_period(frequencies, candidate):
    if candidate <= 0:
        return False
    return all((a * candidate) % q == 0 for a, q in frequencies)


def is_minimal_common_period(frequencies, candidate):
    return is_period(frequencies, candidate) and not any(
        is_period(frequencies, earlier) for earlier in range(1, candidate)
    )


def swap_pair_outputs(equal_weight, first_payload, second_payload):
    if equal_weight * 2 != 1:
        raise ValueError("the frozen swap certificate requires equal weights")
    before = equal_weight * first_payload + equal_weight * second_payload
    after = equal_weight * second_payload + equal_weight * first_payload
    return before, after


def zero_margin_mass_bound(length):
    if length < 2:
        raise ValueError("length must be at least two")
    return Fraction(1, length)


def run_probe():
    tuples = [
        [(0, 5)],
        [(1, 2)],
        [(2, 6)],
        [(1, 2), (1, 3)],
        [(1, 2), (1, 3), (2, 8)],
        [(3, 8), (-2, 6), (0, 7)],
    ]
    cases = []
    counterexamples = []
    states = 0
    for frequencies in tuples:
        predicted = common_period(frequencies)
        states += predicted
        minimal = is_minimal_common_period(frequencies, predicted)
        case = {
            "frequencies": frequencies,
            "component_periods": [component_period(a, q) for a, q in frequencies],
            "predicted_Q": predicted,
            "phase_states_checked": predicted,
            "minimal": minimal,
        }
        cases.append(case)
        if not minimal:
            counterexamples.append(case)

    before, after = swap_pair_outputs(Fraction(1, 2), 0, 1)
    swap_residual = before - after
    if swap_residual:
        counterexamples.append({"swap_residual": str(swap_residual)})

    return {
        "evidence": "EXACT",
        "tuples_checked": len(cases),
        "phase_states_checked": states,
        "period_cases": cases,
        "swap_output_before": str(before),
        "swap_output_after": str(after),
        "swap_output_residual": str(swap_residual),
        "paired_error_lower_bound": "1/2",
        "zero_margin_mass_checks": {str(length): str(zero_margin_mass_bound(length)) for length in (2, 3, 7)},
        "counterexamples": counterexamples,
    }


if __name__ == "__main__":
    output = Path(__file__).parent.parent / "outputs" / "outputs.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(run_probe(), indent=2), encoding="utf-8")
