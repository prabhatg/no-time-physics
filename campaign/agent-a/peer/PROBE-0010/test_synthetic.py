"""All deviations used here are artificial. The public 2019 context is excluded from decisions."""
import copy
import json
from pathlib import Path
import unittest

import independent_score as s

CAL = json.loads((Path(__file__).parent / "calibration.json").read_bytes())


def artificial_tables(offset):
    structures = CAL["held_out_structure_read_without_values"]["CCM.M-K8.2021"]
    base = {}
    for lab, method in structures["methods"].items():
        base[lab] = dict(method=method, deviation_mg=offset if method == s.KIBBLE else 0.0,
                         u_result_mg=0.003)
    extra = dict(base)
    extra["CMS/ITRI"] = dict(method=s.XRCD, deviation_mg=0.0, u_result_mg=0.003)
    return {"2021": {"participants": base}, "2024": {"participants": extra}}


class SyntheticChecks(unittest.TestCase):
    def test_competing_worlds(self):
        self.assertEqual(s.evaluate(CAL, artificial_tables(.0444))["outcome"], "PASS")
        self.assertEqual(s.evaluate(CAL, artificial_tables(0.0))["outcome"], "FAIL-TRANSFER")
        mixed = artificial_tables(0.0)
        mixed["2024"] = artificial_tables(.0444)["2024"]
        self.assertEqual(s.evaluate(CAL, mixed)["outcome"], "UNRESOLVED")

    def test_reference_cancellation(self):
        data = artificial_tables(.0444)
        score = s.evaluate(CAL, data)
        for table in data.values():
            for row in table["participants"].values():
                row["deviation_mg"] += .031
        shifted = s.evaluate(CAL, data)
        self.assertAlmostEqual(score["held"]["2021"]["primary"]["D_mg"],
                               shifted["held"]["2021"]["primary"]["D_mg"], places=14)
        self.assertEqual(score["outcome"], shifted["outcome"])

    def test_correlation_and_denominator(self):
        data = artificial_tables(.01)
        row = s.evaluate(CAL, data)["held"]["2024"]
        self.assertGreater(row["xrcd_rho_05"]["u_D_mg"],row["primary"]["u_D_mg"])
        self.assertEqual(row["xrcd_rho_05"]["D_mg"],row["primary"]["D_mg"])
        del data["2024"]["participants"]["NIM"]
        with self.assertRaises(ValueError):
            s.evaluate(CAL, data)

    def test_2019_is_context_only(self):
        cal = copy.deepcopy(CAL)
        reference = s.evaluate(cal, artificial_tables(.01))
        cal["seen_not_scored"]["participants"]["NRC"]["deviation_mg"] = 99.0
        mutated = s.evaluate(cal, artificial_tables(.01))
        self.assertEqual(reference["outcome"], mutated["outcome"])
        self.assertEqual(reference["held"], mutated["held"])
        self.assertNotEqual(reference["context_2019"]["D_mg"], mutated["context_2019"]["D_mg"])


if __name__ == "__main__":
    unittest.main()
