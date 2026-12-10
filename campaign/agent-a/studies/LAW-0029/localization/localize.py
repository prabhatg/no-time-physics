"""Deterministic synthetic control rehearsal for the LAW-0029 phase-memory extension."""
from dataclasses import dataclass, replace
import json
import random


@dataclass(frozen=True)
class Calibration:
    # All response/bound fields refer to a *difference* between paired histories.
    # Relative monitor-gain tolerance is relative to the calibration estimate.
    monitor_gain: float = 0.5
    relative_gain_tolerance: float = 0.01
    mean_error: float = 0.00002
    contrast_channel_error: float = 0.00002
    unmodeled_increment_bound: float | None = 0.00002
    sensitivity_asymmetry: float = 0.5
    reader_step_error: float = 0.00005
    material_impulse_l1_error: float = 0.00005
    phase_observation_error: float = 0.0005
    injection_between_ion_and_reader: bool = True


def convolve(x, kernel):
    return [sum(kernel[k] * x[i-k] for k in range(min(i+1, len(kernel))))
            for i in range(len(x))]


def lag_impulse(n, retention, gain):
    return ([1-gain*retention]
            + [gain*(1-retention)*retention**k for k in range(1, n)])


def reader_step(n, ret, gain):
    # A step response (phase out / applied phase) at each lag, including zero.
    return [1-gain*ret**(k+1) for k in range(n)]


def interval(value, radius):
    return [value-radius, value+radius]


def overlap(left, right):
    return max(left[0], right[0]) <= min(left[1], right[1])


def estimate_increments(mean_read, contrast_read, cal):
    # Monitor measures u, beta*v. The local phase increment is u + a*v.
    beta_min = cal.monitor_gain*(1-cal.relative_gain_tolerance)
    if beta_min <= 0 or cal.unmodeled_increment_bound is None:
        raise ValueError("local drive has an unbounded sensitivity projection")
    estimate, error = [], []
    for mean, contrast in zip(mean_read, contrast_read, strict=True):
        v_hat = contrast/cal.monitor_gain
        v_error = (cal.contrast_channel_error
                   + abs(contrast)*cal.relative_gain_tolerance)/beta_min
        estimate.append(mean+cal.sensitivity_asymmetry*v_hat)
        error.append(cal.mean_error + abs(cal.sensitivity_asymmetry)*v_error
                     + cal.unmodeled_increment_bound)
    return estimate, error


def forecast(increments, errors, step, kernel, delta_kernel, cal):
    # filter in increments, accumulate to phase, apply physical reader.
    # Response to an increment is the *step* response of the phase reader.
    if len(step) < len(increments):
        raise ValueError("injection response does not span the held sequence")
    filtered = convolve(increments, kernel)
    filtered_errors = convolve(errors, [abs(c) for c in kernel])
    for j in range(len(filtered_errors)):
        filtered_errors[j] += delta_kernel*max(
            abs(x)+e for x, e in zip(increments[:j+1], errors[:j+1], strict=True))
    response = step[:len(increments)][::-1]
    center = sum(s*x for s, x in zip(response, filtered, strict=True))
    radius = sum(abs(s)*e + cal.reader_step_error*(abs(x)+e)
                 for s, x, e in zip(response, filtered, filtered_errors, strict=True))
    return interval(center, radius)


def gate_pair(material, ordinary, obs_error):
    # Require disjoint possible measured values after observation error.
    return (material[1]+2*obs_error < ordinary[0]
            or ordinary[1]+2*obs_error < material[0])


def trial(m, tail, config, *, ordinary_reader_lag=False, true_material=False,
          upstream_lag=False):
    if not config.injection_between_ion_and_reader:
        raise ValueError("injection misses the suspected phase-reader response")
    drive = [2.0]*m + [-2.0]*m + [0.0]*tail
    n = len(drive)
    mat = lag_impulse(n, 0.8, 0.16)
    step = reader_step(n, 0.8, 0.16 if ordinary_reader_lag else 0.0)
    # Fabricate two within-marker half-window values with mean u and asymmetry v.
    # Finite-bandwidth attenuation affects only the measured contrast channel.
    u = drive
    local = convolve(drive, mat) if upstream_lag else drive
    v = [(d-mean)/config.sensitivity_asymmetry for d, mean in zip(local, u)]
    measured_contrast = [config.monitor_gain*x for x in v]
    estimate, uncertainty = estimate_increments(u, measured_contrast, config)
    ordinary = forecast(estimate, uncertainty, step, [1.0], 0.0, config)
    candidate = forecast(estimate, uncertainty, step, mat,
                         config.material_impulse_l1_error, config)
    # Independent forward calculation, using recursive states and filtering phase.
    z = p = reader = 0.0
    for d in local:
        z = 0.8*z + 0.2*d
        p += (0.84*d+0.16*z) if true_material else d
        reader = 0.8*reader+0.2*p
    observed = (0.84*p+0.16*reader) if ordinary_reader_lag else p
    observed_band = interval(observed, config.phase_observation_error)
    return dict(m=m, tail=tail, ordinary=ordinary, material=candidate,
                synthetic_observation=observed,
                separated=gate_pair(candidate, ordinary, config.phase_observation_error),
                ordinary_compatible=overlap(observed_band, ordinary),
                material_compatible=overlap(observed_band, candidate))


def nullspace_witness():
    # Even a perfect phase reader cannot separate the worlds at zero monitor gain.
    signal = [2.0]*7+[-2.0]*7+[0.0]*8
    a = 0.5
    material = convolve(signal, lag_impulse(len(signal), 0.8, 0.16))
    hidden_v = [(y-x)/a for y, x in zip(material, signal)]
    conventional = [x+a*v for x,v in zip(signal, hidden_v)]
    records_difference = max(abs(y-x) for x,y in zip(material,conventional))
    assert records_difference < 1e-14 and max(map(abs, hidden_v)) > 0.4
    return dict(max_abs_hidden_v=max(map(abs, hidden_v)),
                max_abs_increment_disagreement=records_difference,
                monitor_outputs_identical=True)


def adversarial_bound_check():
    # Independently perturb monitor gain, both channels, model response, step
    # response and true increments at their bounded endpoints, with shared signs.
    rng = random.Random(29)
    c = Calibration()
    sign = lambda: rng.choice((-1, 1))
    for _ in range(256):
        n = rng.randint(3, 28)
        g = c.monitor_gain*(1+sign()*c.relative_gain_tolerance)
        u = [rng.uniform(-2.0, 2.0) for _ in range(n)]
        v = [rng.uniform(-1.0, 1.0) for _ in range(n)]
        mean = [x+sign()*c.mean_error for x in u]
        contrast = [g*x+sign()*c.contrast_channel_error for x in v]
        estimate, errors = estimate_increments(mean, contrast, c)
        true_d = [a+c.sensitivity_asymmetry*b+sign()*c.unmodeled_increment_bound
                  for a, b in zip(u, v)]
        kernel = lag_impulse(n, 0.8, 0.16)
        actual_kernel = kernel.copy()
        actual_kernel[rng.randrange(n)] += sign()*c.material_impulse_l1_error
        step = reader_step(n, 0.8, 0.16)
        actual_step = [s+sign()*c.reader_step_error for s in step]
        lo, hi = forecast(estimate, errors, step, kernel,
                          c.material_impulse_l1_error, c)
        phase = sum(k*x for k, x in zip(actual_step[::-1], convolve(true_d, actual_kernel)))
        assert lo <= phase <= hi
    return 256


def gain_threshold():
    # Only for the flat synthetic fixture with v=0, where separability is monotone
    # in the lower bound on monitor gain at fixed calibration/readout precision.
    low, high = 0.0001, 0.5
    for _ in range(34):
        middle = (low+high)/2
        cfg = replace(Calibration(), monitor_gain=middle)
        good = all(trial(m, t, cfg)["separated"] for m in (7,32) for t in (0,8))
        if good:
            high = middle
        else:
            low = middle
    return [low, high]


def run():
    c = Calibration()
    runs = {}
    for name, cfg, kwargs in [
        ("material", c, dict(true_material=True)),
        ("ordinary_reader", c, dict(ordinary_reader_lag=True)),
        ("ordinary_trap", c, dict(upstream_lag=True)),
        ("material_and_reader", c, dict(true_material=True, ordinary_reader_lag=True)),
        ("weak_bandwidth", replace(c, monitor_gain=0.0001), dict(true_material=True)),
        ("imprecise_reader", replace(c, reader_step_error=0.1), dict(true_material=True)),
    ]:
        rows = [trial(m, tail, cfg, **kwargs) for m in (7,32) for tail in (0,8)]
        eligible = all(row["separated"] for row in rows)
        if not eligible:
            result = "unqualified"
        elif all(row["material_compatible"] and not row["ordinary_compatible"] for row in rows):
            result = "material model only within the two registered classes"
        elif all(row["ordinary_compatible"] and not row["material_compatible"] for row in rows):
            result = "ordinary model only within the two registered classes"
        else:
            result = "unresolved or model failure"
        runs[name] = dict(result=result, windows=rows)
    assert all(runs[key]["result"].startswith("material model") for key in ("material","material_and_reader"))
    assert all(runs[key]["result"].startswith("ordinary model") for key in ("ordinary_reader","ordinary_trap"))
    assert all(runs[key]["result"]=="unqualified" for key in ("weak_bandwidth","imprecise_reader"))
    rejected = {}
    for name, cfg in [("zero contrast gain", replace(c, monitor_gain=0.0)),
                      ("missing residual bound", replace(c, unmodeled_increment_bound=None)),
                      ("wrong injection plane", replace(c, injection_between_ion_and_reader=False))]:
        try:
            trial(7, 0, cfg)
        except ValueError as error:
            rejected[name] = str(error)
        else:
            raise AssertionError(name)
    return dict(kind="synthetic identifiability and uncertainty rehearsal",
                calibration=c.__dict__, runs=runs, rejected=rejected,
                zero_bandwidth_witness=nullspace_witness(),
                flat_fixture_gain_threshold_bracket=gain_threshold(),
                bounded_perturbation_checks=adversarial_bound_check())


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True, indent=2, allow_nan=False))
