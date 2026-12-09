"""Independent recalculation of three B137 published-summary comparisons."""

import csv
import sys
from decimal import Decimal, localcontext
from pathlib import Path


ROOT = Path(__file__).resolve().parent
LIGHT_SPEED_M_PER_S = Decimal(299792458)


def strontium_gradient(g_m_per_s_squared):
    """Fractional-frequency gradient in units of 1e-20 per mm, in Fig. 1a axes."""
    per_metre = -g_m_per_s_squared / LIGHT_SPEED_M_PER_S**2
    return per_metre * Decimal("0.001") / Decimal("1e-20")


def evaluate(measurement):
    # Unit exponents and precession coefficients are dimensionless by definition.
    predictions = {
        "T368": strontium_gradient(Decimal("9.80")),
        "T369": Decimal(1),
        "G430": Decimal(1),
    }
    prediction = predictions[measurement["study"]]
    reading = Decimal(measurement["reading"])
    uncertainties = [Decimal(u) for u in measurement["uncertainties"].split("|")]
    sigma = sum(u**2 for u in uncertainties).sqrt()
    rival = Decimal(0)
    return prediction, sigma, (prediction - reading) / sigma, (rival - reading) / sigma


def check_rounding(value, reported_text, study):
    # Last displayed decimal in the recovery table sets the comparison precision.
    expected = Decimal(reported_text)
    if value.quantize(expected) != expected:
        raise ValueError(f"{study}: recovery table quotes {expected}; calculated {value}")


def main():
    with (ROOT / "measurements.csv").open(encoding="utf-8", newline="") as stream:
        measurements = list(csv.DictReader(stream))
    if [row["study"] for row in measurements] != ["T368", "T369", "G430"]:
        raise ValueError("Expected one input row for each of T368, T369 and G430")

    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["study", "reading", "sigma", "candidate", "rival", "candidate_pull",
                     "rival_pull", "candidate_within_2sigma", "rival_within_2sigma"])
    for row in measurements:
        study = row["study"]
        with localcontext() as context:
            context.prec = 50
            candidate, sigma, candidate_pull, rival_pull = evaluate(row)
            check_rounding(candidate, row["reported_prediction"], study)
            check_rounding(candidate_pull, row["reported_candidate_pull"], study)
            check_rounding(rival_pull, row["reported_rival_pull"], study)

            # These formulae have no grid. Vary arithmetic precision separately.
            context.prec = 28
            lower_precision = evaluate(row)
            if any(abs(a - b) >= Decimal("1e-24") for a, b in
                   zip(lower_precision, (candidate, sigma, candidate_pull, rival_pull))):
                raise ValueError(f"{study}: precision check failed")

        writer.writerow([study, row["reading"], f"{sigma:.12f}", f"{candidate:.12f}",
                         "0", f"{candidate_pull:+.12f}", f"{rival_pull:+.12f}",
                         abs(candidate_pull) <= 2, abs(rival_pull) <= 2])


if __name__ == "__main__":
    main()
