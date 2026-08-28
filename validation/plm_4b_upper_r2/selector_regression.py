from fractions import Fraction
from math import log, sqrt


ETA = 1 / 64
C0 = 4
DELTA = ETA / C0


def branch(a, s, b, t):
    return "O" if a + s <= b + t else "R"


def scores(a, s, b, t):
    x = a + s
    y = b + t
    A = a + s * s
    D = x * y
    t_mu = a * y + x * x
    t_pi = b * x + y * y
    V = min(A, D, t_mu, t_pi)
    W = min(t_mu, t_pi)
    selected = t_mu if x <= y else t_pi
    return {
        "A": A,
        "D": D,
        "T_mu": t_mu,
        "T_pi": t_pi,
        "V": V,
        "W": W,
        "selected": selected,
    }


def budgets(a, s, b, t, n):
    if n < 1:
        raise ValueError("n must be a positive integer")
    x = float(a + s)
    y = float(b + t)
    h = sqrt(log(float(n) * 2.718281828459045) / float(n))
    bar_s = C0 * max(float(s), h)
    bar_t = C0 * max(float(t), h)
    selected = "O" if x <= y else "R"
    if selected == "O" and bar_s <= ETA:
        d = min(6.0, 64.0 * (y + bar_s + float(n) ** -4))
        return {
            "branch": selected,
            "action": "O",
            "h": h,
            "bar": bar_s,
            "d": d,
            "lambda": (bar_s / d) ** 2,
        }
    if selected == "R" and bar_t <= ETA:
        d = min(18.0, 64.0 * (x + y + bar_t + float(n) ** -4))
        return {
            "branch": selected,
            "action": "R",
            "h": h,
            "bar": bar_t,
            "d": d,
            "lambda": (bar_t / d) ** 2,
        }
    return {
        "branch": selected,
        "action": "fallback",
        "h": h,
        "bar": bar_s if selected == "O" else bar_t,
        "d": None,
        "lambda": None,
    }


def fallback_certificate(a, s, b, t, n):
    route = budgets(a, s, b, t, n)
    if route["action"] != "fallback":
        return {"fallback": False, "term": None, "lower_bound": 0.0}
    h = route["h"]
    if h > DELTA:
        return {
            "fallback": True,
            "term": "q",
            "lower_bound": DELTA**2 / 2,
        }
    if route["branch"] == "O":
        s_value = float(s)
        if float(t) >= s_value / 2:
            return {
                "fallback": True,
                "term": "M",
                "lower_bound": DELTA**2 / 4,
            }
        return {
            "fallback": True,
            "term": "P",
            "lower_bound": DELTA**2 / 2,
        }
    t_value = float(t)
    if float(s) >= t_value / 2:
        return {
            "fallback": True,
            "term": "M",
            "lower_bound": DELTA**2 / 4,
        }
    return {
        "fallback": True,
        "term": "O",
        "lower_bound": DELTA**2 / 2,
    }


def r1_fixture(n):
    r = Fraction(1, round(n ** Fraction(1, 4)))
    route = budgets(r, 0, Fraction(1, 2), 0, n)
    vals = scores(r, 0, Fraction(1, 2), 0)
    return {
        **route,
        "r": r,
        "target": vals["selected"],
    }


def main():
    grid = [Fraction(i, 8) for i in range(9)]
    checked = 0
    for a in grid:
        for s in grid:
            for b in grid:
                for t in grid:
                    vals = scores(a, s, b, t)
                    assert vals["V"] <= vals["W"] <= 4 * vals["V"]
                    assert vals["selected"] <= 2 * vals["W"]
                    checked += 1
    fixture = r1_fixture(10**16)
    print(f"EXACT_GRID_POINTS={checked}")
    print("REDUNDANCY_AND_SELECTOR=PASS")
    print(f"R1_ROUTE={fixture['action']}")
    print(f"R1_LAMBDA_POSITIVE={fixture['lambda'] > 0}")


if __name__ == "__main__":
    main()
