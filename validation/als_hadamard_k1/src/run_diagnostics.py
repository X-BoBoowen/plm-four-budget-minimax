"""Four bounded post-derivation perturbation diagnostics for K1."""

import numpy as np

from validation.als_hadamard_k1.src.hadamard_k1 import (
    build_construction,
    cp_tensor,
    diagonal_tensor,
    khatri_rao,
    sequential_sweep,
)


def metrics(target, factors):
    P, Q, R = factors
    represented = cp_tensor(P, Q, R)
    relative_loss = np.linalg.norm(target - represented) / np.linalg.norm(target)
    updated = sequential_sweep(target, P, Q, R, "float")
    fixed_residual = np.sqrt(
        sum(np.linalg.norm(new - old) ** 2 for new, old in zip(updated, factors))
    )
    gram_min = min(
        np.linalg.eigvalsh(khatri_rao(left, right).T @ khatri_rao(left, right))[0]
        for left, right in ((Q, R), (P, R), (P, Q))
    )
    return relative_loss, fixed_residual, gram_min, updated


def cases(P, Q, R, epsilon):
    zero = np.zeros_like(P)

    missing = [P.copy(), Q.copy(), R.copy()]
    for factor in missing:
        factor[8, 0] += epsilon

    cross = [P.copy(), Q.copy(), R.copy()]
    cross[0][4, 0] += epsilon
    cross[1][4, 0] += epsilon
    cross[2][4, 0] += epsilon

    rng = np.random.default_rng(20260810)
    random_parts = [rng.normal(size=P.shape) for _ in range(3)]
    norm = np.sqrt(sum(np.linalg.norm(part) ** 2 for part in random_parts))
    ambient = [base + epsilon * part / norm for base, part in zip((P, Q, R), random_parts)]

    scaling = [P.copy(), Q.copy(), R.copy()]
    scaling[0][:, 0] *= 1 + epsilon
    scaling[1][:, 0] /= 1 + epsilon

    return {
        "missing_triple": missing,
        "cross_block_triple": cross,
        "seeded_ambient": ambient,
        "finite_scaling_gauge": scaling,
    }


def main():
    construction = build_construction(4, 4, "float")
    base = (construction["P"], construction["Q"], construction["R"])
    target = diagonal_tensor(16, "float")
    for epsilon in (1e-3, 1e-2):
        for name, factors in cases(*base, epsilon).items():
            current = tuple(factors)
            for sweep in range(6):
                loss, fixed_residual, gram_min, updated = metrics(target, current)
                print(
                    f"epsilon={epsilon:.0e} case={name} sweep={sweep} "
                    f"relative_loss={loss:.16e} fixed_residual={fixed_residual:.16e} "
                    f"gram_min={gram_min:.16e}"
                )
                current = updated


if __name__ == "__main__":
    main()
