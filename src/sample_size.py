"""Optimistic session-based feasibility check for the two target Grattol SKUs.

This is NOT a final experiment power analysis. The outcome is cart-to-purchase,
but the historical denominator is carted product-sessions, not unique users.
A real experiment must randomise users and account for repeat sessions, so the
durations below are lower-bound illustrations. The script does not size the
pre-cart Product Confidence Panel; that needs a reproduced add-to-cart baseline.
"""
import math
from statistics import NormalDist

BASELINE = 156 / 819
TARGET_CART_SESSIONS = 819
OBSERVED_MONTHS = 5
MONTHLY_CART_SESSIONS = TARGET_CART_SESSIONS / OBSERVED_MONTHS
ALPHA = 0.05
POWER = 0.80

Z_ALPHA = NormalDist().inv_cdf(1 - ALPHA / 2)
Z_BETA = NormalDist().inv_cdf(POWER)


def sample_size_per_arm(control: float, treatment: float) -> int:
    """Approximate independent two-proportion sample size for equal-sized arms."""
    if not (0 < control < 1 and 0 < treatment < 1):
        raise ValueError("Control and treatment rates must be between 0 and 1.")
    if math.isclose(control, treatment):
        raise ValueError("Treatment must differ from control.")
    pooled = (control + treatment) / 2
    numerator = (
        Z_ALPHA * math.sqrt(2 * pooled * (1 - pooled))
        + Z_BETA
        * math.sqrt(control * (1 - control) + treatment * (1 - treatment))
    ) ** 2
    return math.ceil(numerator / (treatment - control) ** 2)


if __name__ == "__main__":
    print(f"Reported target cart-to-purchase baseline: {BASELINE:.2%} (156/819)")
    print(f"Historical target cart sessions/month: {MONTHLY_CART_SESSIONS:.1f}")
    print("Illustrative two-sided alpha=5%, power=80%; sessions, not unique users.")
    for uplift in (0.10, 0.15, 0.20):
        treatment = BASELINE * (1 + uplift)
        per_arm = sample_size_per_arm(BASELINE, treatment)
        total = 2 * per_arm
        months = total / MONTHLY_CART_SESSIONS
        print(
            f"{uplift:>4.0%} relative lift | target={treatment:.2%} | "
            f"n/arm={per_arm:,} | total={total:,} | "
            f"historical acquisition={months:.1f} months + 7-day maturation"
        )
