"""Independent spin/path/marker circuit, followed by a per-issued-trial detector.

Four latent outcomes in RAW_ORDER. An arbitrary calibrated response matrix can
extend these to recorded outcomes, including partial or complete missingness.
The circuit contains no registered echo probability formulas.
"""
import argparse
import json

import numpy as np


RAW_ORDER = ("bright_no_recoil", "dark_no_recoil", "bright_one_recoil", "dark_one_recoil")


def total_spin_sectors():
    sigma_plus = np.array([[0, 1], [0, 0]], dtype=complex)
    j_plus = np.sqrt(2) * np.diag([1, 1], 1)

    def cartesian(raising, levels):
        return (
            (raising + raising.T.conj()) / 2,
            (raising - raising.T.conj()) / (2j),
            np.diag(levels),
        )

    spin = cartesian(sigma_plus, [0.5, -0.5])
    source = cartesian(j_plus, [1, 0, -1])
    casimir = np.zeros((6, 6), dtype=complex)
    for small, large in zip(spin, source):
        component = np.kron(small, np.eye(3)) + np.kron(np.eye(2), large)
        casimir += component @ component
    eigenvalues, eigenvectors = np.linalg.eigh(casimir)
    projectors = []
    for eigenvalue, multiplicity in ((3.75, 4), (0.75, 2)):
        basis = eigenvectors[:, np.isclose(eigenvalues, eigenvalue, rtol=0, atol=1e-13)]
        if basis.shape[1] != multiplicity:
            raise ValueError("Failed to resolve the registered total-spin sector")
        projectors.append(basis @ basis.conj().T)
    return projectors


def source_basis(angle):
    """Columns of the spin-1 y rotation in descending m order."""
    c, s = np.cos(angle / 2), np.sin(angle / 2)
    t = np.sqrt(2) * c * s
    return np.array([[c*c, -t, s*s], [t, c*c-s*s, -t], [s*s, t, c*c]])


def branch_probabilities(angle, spin_index, pulses, kappa, reference_phase,
                         marker_global_phase, follow_source):
    src = source_basis(angle)
    spin_angle = angle if follow_source else 0.0
    c, s = np.cos(spin_angle / 2), np.sin(spin_angle / 2)
    probe = np.array([[c, -s], [s, c]])[:, spin_index]
    incident = np.kron(probe, src[:, 0])
    bypass = np.column_stack([incident, np.zeros_like(incident)]).astype(complex)
    active = bypass.copy()
    if pulses:
        active = pulses[0] @ active
    if len(pulses) == 2:
        # On a fresh reference marker, apply the conditional isometry |0> ->
        # kappa|0> + sqrt(1-|kappa|^2)|1> for any intermediate recoil.
        no_recoil = np.kron(np.eye(2), np.outer(src[:, 0], src[:, 0].conj()))
        held = no_recoil @ active[:, 0]
        transferred = active[:, 0] - held
        orthogonal = np.sqrt(max(0.0, 1 - abs(kappa)**2))
        active = np.column_stack([held + kappa * transferred, orthogonal * transferred])
        active *= np.exp(1j * marker_global_phase)
        active = pulses[1] @ active
    # Positive reference_phase advances the active arm relative to the bypass.
    active *= np.exp(1j * reference_phase)
    # The 1/2 includes both balanced splitters. Sum unobserved spin/marker
    # amplitudes only after projecting on the selected port and source m.
    by_source_port = np.zeros((3, 2))
    for port, amplitude in enumerate(((bypass + active) / 2, (bypass - active) / 2)):
        for final_m in range(3):
            read_source = np.kron(np.eye(2), src[:, final_m].conj()[None, :])
            by_source_port[final_m, port] = np.linalg.norm(read_source @ amplitude)**2
    if not np.isclose(by_source_port.sum(), 1, atol=3e-13, rtol=0):
        raise ValueError("Lost normalization in the spin/marker circuit")
    if np.max(by_source_port[2]) > 3e-13:
        raise ValueError("A two-step recoil is outside the registered output space")
    return by_source_port[:2].flatten()


def spin_circuit(kappa, angle_separation=np.pi / 2, switch_plus=0.5,
                 polarization=1.0, relative_phases=(np.pi, np.pi),
                 upper_phases=(0.0, 0.0), reference_phase=0.0,
                 marker_global_phase=0.0, follow_source=False):
    """All input phases and angles in radians; kappa is <unmarked|marked>."""
    if not np.isfinite(kappa) or abs(kappa) > 1 + 1e-14:
        raise ValueError("Marker overlap is outside the normalized unit disk")
    if not (0 <= switch_plus <= 1 and -1 <= polarization <= 1):
        raise ValueError("Invalid switch probability or input Bloch polarization")
    if len(relative_phases) != len(upper_phases) or len(relative_phases) > 2:
        raise ValueError("Specify the upper and relative phases of zero to two contacts")
    upper, lower = total_spin_sectors()
    pulses = [np.exp(1j * global_phase) * (upper + np.exp(1j * relative) * lower)
              for relative, global_phase in zip(relative_phases, upper_phases)]
    combined = np.zeros(4)
    for sign, prob_axis in ((1, switch_plus), (-1, 1 - switch_plus)):
        for spin_index, prob_spin in enumerate(((1 + polarization) / 2,
                                                 (1 - polarization) / 2)):
            if prob_axis * prob_spin > 0:
                combined += prob_axis * prob_spin * branch_probabilities(
                    sign * angle_separation / 2, spin_index, pulses, kappa,
                    reference_phase, marker_global_phase, follow_source)
    return combined


def detect(latent, response):
    """Row i is P(issued record j | latent cell i), including missing records."""
    response = np.asarray(response, dtype=float)
    if response.ndim != 2 or response.shape[0] != len(RAW_ORDER):
        raise ValueError("Response must have one row per latent cell")
    if (np.min(response) < 0 or not np.all(np.isfinite(response))
            or not np.allclose(response.sum(axis=1), 1, atol=2e-13, rtol=0)):
        raise ValueError("Response rows must be probability distributions")
    return np.asarray(latent) @ response


def generate(config):
    """Input has cases [{name, kappa:[real,imag], ...}], response, issued, seed.

    Circuit keywords can be overridden per case in the optional circuit object.
    For deterministic replay NumPy PCG64 draws in the listed order.
    """
    labels = config["record_order"]
    if len(set(labels)) != len(labels):
        raise ValueError("Recorded outcome labels must be unique")
    rng = np.random.Generator(np.random.PCG64(config["seed"]))
    tables = []
    for case in config["cases"]:
        latent = spin_circuit(complex(*case["kappa"]), **case.get("circuit", {}))
        registered = detect(latent, case.get("response", config["response"]))
        issued = case.get("issued", config["issued"])
        if not isinstance(issued, int) or issued <= 0 or len(labels) != len(registered):
            raise ValueError("Invalid issue count or record labels")
        counts = rng.multinomial(issued, registered / registered.sum())
        tables.append({"case": case["name"], "issued": issued, "raw_order": RAW_ORDER,
                       "raw_probabilities": latent.tolist(), "record_order": labels,
                       "issued_probabilities": registered.tolist(), "counts": counts.tolist()})
    return tables


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("config")
    parser.add_argument("--counts", help="Also write the scoring input, one 3 by 3 table per case")
    args = parser.parse_args()
    with open(args.config, encoding="utf-8") as fd:
        tables = generate(json.load(fd))
    if args.counts:
        expected = [p + r for p in ("+", "-", "M") for r in ("0", "1", "M")]
        if any(row["record_order"] != expected for row in tables):
            raise ValueError("Scorer export requires the registered 3 by 3 outcome ordering")
        counts = {row["case"]: np.reshape(row["counts"], (3, 3)).tolist() for row in tables}
        with open(args.counts, "w", encoding="utf-8") as fd:
            fd.write(json.dumps(counts, indent=2) + "\n")
    print(json.dumps(tables, indent=2, allow_nan=False))
