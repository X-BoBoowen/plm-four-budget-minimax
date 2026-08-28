from fractions import Fraction
from math import isqrt
import json
from pathlib import Path


def _parameters(mu, lam):
    mu = Fraction(mu)
    lam = Fraction(lam)
    if mu <= 0:
        raise ValueError("mu must be positive")
    if lam < 0:
        raise ValueError("lambda must be nonnegative")
    return mu, lam


def balance_gap(t):
    t = Fraction(t)
    if abs(t) > 1:
        raise ValueError("t must lie in [-1,1]")
    return t * t / 2


def reduced_objective(x, mu, lam):
    mu, lam = _parameters(mu, lam)
    x = Fraction(x)
    if not 0 <= x <= 1:
        raise ValueError("x must lie in [0,1]")
    return mu / (x + mu) + lam * x / 2


def thresholds(mu):
    mu, _ = _parameters(mu, 0)
    return 2 * mu / (1 + mu) ** 2, 2 / mu


def classify_regime(mu, lam):
    mu, lam = _parameters(mu, lam)
    full_threshold, collapse_threshold = thresholds(mu)
    if lam >= collapse_threshold:
        return "collapsed"
    if lam <= full_threshold:
        return "full"
    return "interior"


def _fraction_sqrt(value):
    value = Fraction(value)
    num = isqrt(value.numerator)
    den = isqrt(value.denominator)
    if num * num != value.numerator or den * den != value.denominator:
        raise ValueError("square root is irrational")
    return Fraction(num, den)


def minimizer_x(mu, lam):
    mu, lam = _parameters(mu, lam)
    regime = classify_regime(mu, lam)
    if regime == "collapsed":
        return Fraction(0)
    if regime == "full":
        return Fraction(1)
    return _fraction_sqrt(2 * mu / lam) - mu


def validate_regime(mu, lam, claimed):
    return classify_regime(mu, lam) == claimed


def _derivative_numerator(x, mu, lam):
    mu, lam = _parameters(mu, lam)
    x = Fraction(x)
    return -mu + lam * (x + mu) ** 2 / 2


def run_probe():
    parameter_pairs = [
        (Fraction(1), Fraction(0)),
        (Fraction(1), Fraction(1, 2)),
        (Fraction(1), Fraction(8, 9)),
        (Fraction(1), Fraction(2)),
        (Fraction(1), Fraction(3)),
        (Fraction(1, 2), Fraction(0)),
        (Fraction(1, 2), Fraction(4, 9)),
        (Fraction(2), Fraction(4, 9)),
        (Fraction(2), Fraction(1)),
    ]
    cases = []
    counterexamples = []
    regimes = set()
    for mu, lam in parameter_pairs:
        regime = classify_regime(mu, lam)
        regimes.add(regime)
        full_threshold, collapse_threshold = thresholds(mu)
        case = {
            "mu": str(mu),
            "lambda": str(lam),
            "full_threshold": str(full_threshold),
            "collapse_threshold": str(collapse_threshold),
            "regime": regime,
            "derivative_at_0_numerator": str(_derivative_numerator(0, mu, lam)),
            "derivative_at_1_numerator": str(_derivative_numerator(1, mu, lam)),
        }
        try:
            x = minimizer_x(mu, lam)
            case["minimizer_x"] = str(x)
            candidate_values = {
                "x=0": reduced_objective(0, mu, lam),
                "x=1": reduced_objective(1, mu, lam),
                "x=predicted": reduced_objective(x, mu, lam),
            }
            case["objective_values"] = {key: str(value) for key, value in candidate_values.items()}
            if candidate_values["x=predicted"] > min(candidate_values.values()):
                counterexamples.append(case)
        except ValueError:
            case["minimizer_x"] = "IRRATIONAL_SYMBOLIC_ONLY"
        cases.append(case)

    gap_checks = {str(t): str(balance_gap(t)) for t in (Fraction(0), Fraction(1, 2), Fraction(2, 3), Fraction(1))}
    return {
        "evidence": "EXACT",
        "parameter_cases": len(cases),
        "regimes_seen": sorted(regimes),
        "cases": cases,
        "balance_gap_checks": gap_checks,
        "counterexamples": counterexamples,
    }


if __name__ == "__main__":
    output = Path(__file__).parent.parent / "outputs" / "outputs.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(run_probe(), indent=2), encoding="utf-8")
