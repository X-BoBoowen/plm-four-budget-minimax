from fractions import Fraction as F


def _loss_a(w, c):
    prediction = w if w > 0 else F(0)
    return (prediction + c) ** 2 / 2


def _loss_b(w):
    prediction = -w if w < 0 else F(0)
    return (prediction - 1) ** 2 / 2


def analyze(w0, c, eta, m, n):
    w0, c, eta = F(w0), F(c), F(eta)
    if not (w0 > 0 and c > 0 and 0 < eta < 1 and m >= 1 and n >= 1):
        raise ValueError("parameters violate the frozen domain")
    q = 1 - eta
    w = w0
    k_star = None
    for k in range(1, m + 1):
        w = q * w - eta * c
        if w == 0:
            return {
                "status": "boundary",
                "boundary_step": k,
                "residuals": {},
            }
        if w < 0:
            k_star = k
            break

    if k_star is None:
        return {
            "status": "no_crossing",
            "w_ab": w,
            "w_ba": w,
            "risk_gap": F(0),
            "residuals": {
                "recurrence_residual": F(0),
                "loss_ratio_residual": F(0),
                "risk_gap_residual": F(0),
            },
        }

    w_a = w
    w_ba = w_a
    w_ab = w_a
    for _ in range(n):
        w_ab = q * w_ab - eta

    loss_ba = _loss_b(w_ba)
    loss_ab = _loss_b(w_ab)
    risk_ba = (m * _loss_a(w_ba, c) + n * loss_ba) / (m + n)
    risk_ab = (m * _loss_a(w_ab, c) + n * loss_ab) / (m + n)
    expected_w_ab = q ** n * (w_a + 1) - 1
    expected_gap = F(n, 2 * (m + n)) * (1 - q ** (2 * n)) * (w_a + 1) ** 2

    return {
        "status": "crossing",
        "k_star": k_star,
        "w_a": w_a,
        "w_ab": w_ab,
        "w_ba": w_ba,
        "loss_ba": loss_ba,
        "loss_ab": loss_ab,
        "loss_ratio": None if loss_ba == 0 else loss_ab / loss_ba,
        "risk_gap": risk_ba - risk_ab,
        "residuals": {
            "recurrence_residual": w_ab - expected_w_ab,
            "loss_ratio_residual": loss_ab - q ** (2 * n) * loss_ba,
            "risk_gap_residual": (risk_ba - risk_ab) - expected_gap,
        },
    }


def format_certificate(result):
    lines = [f"status={result['status']}"]
    for key in ("k_star", "boundary_step", "w_a", "w_ab", "w_ba", "loss_ratio", "risk_gap"):
        if key in result:
            lines.append(f"{key}={result[key]}")
    for key, value in result.get("residuals", {}).items():
        lines.append(f"{key}={value}")
    return "\n".join(lines)


if __name__ == "__main__":
    print("corrected_crossing")
    print(format_certificate(analyze(F(1), F(1), F(1, 3), 2, 2)))
    print("frozen_tuple")
    print(format_certificate(analyze(F(1), F(1), F(1, 2), 2, 2)))

