"""Prepare the apparatus settings from the registered nominal detector calibrations."""
import json


def make_config():
    port_labels = ("+", "-", "M")
    recoil_labels = ("0", "1", "M")

    def response(correct, reported, missing, flip):
        if reported == "M":
            return missing
        return (1 - missing) * ((1 - flip) if reported == correct else flip)

    # This ordering must match RAW_ORDER in apparatus.py.
    raw = [("+", "0"), ("-", "0"), ("+", "1"), ("-", "1")]
    cells = [(port, recoil) for port in port_labels for recoil in recoil_labels]
    detector = [[response(source_port, port, 0.024, 0.003)
                 * response(source_recoil, recoil, 0.037, 0.002)
                 for port, recoil in cells] for source_port, source_recoil in raw]
    cases = [{"name": "overlap1", "kappa": [1.0, 0.0]},
             {"name": "overlap04", "kappa": [0.4, 0.0]},
             {"name": "overlap0", "kappa": [0.0, 0.0]},
             {"name": "aligned0", "kappa": [0.0, 0.0],
              "circuit": {"follow_source": True}},
             {"name": "inert04", "kappa": [1.0, 0.0]}]
    return {"cases": cases, "record_order": [p + r for p, r in cells],
            "response": detector, "issued": 100000, "seed": 218570}


if __name__ == "__main__":
    print(json.dumps(make_config(), indent=2))
