"""Pre-issue internal checks; only public commissioning and local forecast as inputs."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad

import predict


def check(forecast):
    x = np.asarray(forecast["joint_fit"]["standardized_metrology_and_weights"])
    s, _ = predict.unpack(x)
    d, ends, _ = predict.flight_data(s)
    max_phase_error = 0.
    for n in (1, 2):
        analytic = predict.polarization(d, ends, n, s)
        omega = 2*np.pi*n*s["frequency"]/predict.PERIOD
        for i, path in enumerate(d[:, 4]):
            # An independent scalar integral over absolute flight times,
            # then uniform drive phase by direct trigonometric averaging.
            start = 0.
            components = np.zeros(2)
            for duration in path:
                def height(t):
                    return predict.G*(t-start)*(start+duration-t)/2
                for j, trig in enumerate([np.cos, np.sin]):
                    components[j] += quad(lambda t: height(t)*trig(omega*t),
                                          start, start+duration, epsabs=1e-14)[0]
                start += duration
            phi = 2*np.pi*np.arange(128)/128
            value = np.cos(predict.GRADIENT_GYRO*s["gradient"]*
                           (components[0]*np.cos(phi)-components[1]*np.sin(phi))).mean()
            max_phase_error = max(max_phase_error, abs(value-analytic[i, 4]))
    assert max_phase_error < 1e-12
    q0, q50 = [forecast["models"][k] for k in ("q0", "q50")]
    max_pointer = np.max(np.abs(np.array(q0["mean"][:8])-q50["mean"][:8]))
    assert max_pointer < 2e-14
    min_eigen = np.inf
    max_cov_difference = 0.
    for m in forecast["models"].values():
        analytic = np.asarray(m["joint_event_cov"]) + m["joint_shared_calibration_cov"]
        max_cov_difference = max(max_cov_difference, np.max(abs(analytic[:13,:13]-m["cov"])))
        min_eigen = min(min_eigen, np.linalg.eigvalsh(analytic).min())
    assert min_eigen > 0 and max_cov_difference < 1e-15
    return {"route_harmonic_quadrature_checks":12, "maximum_abs_polarization_error":max_phase_error,
            "maximum_abs_pointer_q0_q50_difference":max_pointer,
            "minimum_joint_predictive_eigenvalue_all_models":min_eigen,
            "maximum_abs_primary_cov_decomposition_error":max_cov_difference}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("forecast", type=Path)
    args = parser.parse_args()
    print(json.dumps(check(json.loads(args.forecast.read_bytes())), indent=2))
