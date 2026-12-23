"""Approximate two-arm sample-size planning for two independent proportions."""
import math
from statistics import NormalDist

BASELINE = 1123 / 21018
MONTHLY_ELIGIBLE_USERS = 21018 / 5
ALPHA = 0.05
POWER = 0.80
Z_ALPHA = NormalDist().inv_cdf(1 - ALPHA / 2)
Z_BETA = NormalDist().inv_cdf(POWER)

def sample_size_per_arm(control: float, treatment: float) -> int:
    pooled = (control + treatment) / 2
    numerator = (
        Z_ALPHA * math.sqrt(2 * pooled * (1 - pooled))
        + Z_BETA * math.sqrt(
            control * (1 - control) + treatment * (1 - treatment)
        )
    ) ** 2
    return math.ceil(numerator / (treatment - control) ** 2)

if __name__ == "__main__":
    print(f"Historical baseline: {BASELINE:.2%}")
    print(f"Eligible users/month (historical): {MONTHLY_ELIGIBLE_USERS:.0f}")
    for uplift in (0.10, 0.15, 0.20, 0.25, 0.30, 0.40, 0.50):
        target = BASELINE * (1 + uplift)
        n_arm = sample_size_per_arm(BASELINE, target)
        total = 2 * n_arm
        print(
            f"{uplift:>4.0%} uplift | target={target:.2%} | "
            f"n/arm={n_arm:,} | total={total:,} | "
            f"months={total / MONTHLY_ELIGIBLE_USERS:.2f}"
        )
