"""Cartesian spin propagation, force integration and finite issued records.
This instrument never reads the analytical forecast or its functions.
"""
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp

HERE = Path(__file__).resolve().parent
C = json.loads((HERE / "settings.json").read_text())


def source_weights(theta, mark):
    """Flatten port/recoil in order 00,10,01,11. Keep the same source throughout."""
    plus = np.array([[0., np.sqrt(2), 0.], [0., 0., np.sqrt(2)], [0., 0., 0.]])
    z = np.diag([1., 0., -1.])
    j = [(plus + plus.T)/2, (plus - plus.T)/(2j), z]
    s = [np.array([[0, 1], [1, 0]])/2, np.array([[0, -1j], [1j, 0]])/2, np.diag([.5, -.5])]
    total = sum(np.kron(spin, source) for spin, source in zip(s, j))
    vals, vecs = np.linalg.eigh(total)
    contact = (vecs * np.where(vals < 0, -1., 1.)) @ vecs.conj().T
    state = np.kron([np.cos(theta/2), np.sin(theta/2)], [1., 0., 0.])
    first = contact @ state
    tagged = np.zeros((6, 2), dtype=complex)
    for idx, amplitude in enumerate(first):
        tagged[idx, int(mark and idx % 3 != 0)] = amplitude
    active = contact @ tagged
    bypass = np.zeros_like(active)
    bypass[:, 0] = state
    result = np.zeros(4)
    for port, signal in enumerate(((bypass + active)/2, (bypass - active)/2)):
        for idx, pair in enumerate(signal):
            assert idx % 3 != 2 or np.linalg.norm(pair) < 1e-14
            result[port + 2*int(idx % 3 == 1)] += np.vdot(pair, pair).real
    assert abs(result.sum()-1) < 2e-14
    return result/result.sum()


def flight(p0, force, omega, hazard):
    mass, light_speed = C["mass"], C["c"]
    def ode(_t, state):
        pos, momentum, phase, survival = state
        gamma = np.sqrt(1 + (momentum/(mass*light_speed))**2)
        return (momentum/(mass*gamma), -force, omega/gamma, -hazard*survival/gamma)
    def turn(_t, state):
        return state[1]
    def reunion(_t, state):
        return state[0]
    turn.direction = -1
    reunion.direction = -1
    reunion.terminal = True
    sol = solve_ivp(ode, (0., 20.), [0., p0, 0., 1.],
                    events=(turn, reunion), rtol=8e-12, atol=3e-13, max_step=.04)
    if not sol.success or any(len(xs) != 1 for xs in sol.y_events):
        raise ArithmeticError(f"Failed physical return for momentum {p0}")
    x_turn = sol.y_events[0][0][0]
    x_final, p_final, phase, remaining = sol.y_events[1][0]
    pitch = C["stage_pitch"]
    kinetic = lambda p: mass*light_speed**2 * (np.sqrt(1+(p/(mass*light_speed))**2)-1)
    max_energy_error = float(np.max(np.abs(kinetic(sol.y[1]) + force*sol.y[0] - kinetic(p0))))
    assert abs(x_final) < 1e-9 and abs(p_final + p0) < 1e-9
    assert max_energy_error < C["energy_budget_tolerance"]
    return {"p_launch": p0, "p_capture": p_final, "x_turn": x_turn,
            "encoder_bin": int(round(x_turn/pitch)), "ramsey": (1+np.cos(phase))/2,
            "survivor": remaining, "drive_work": kinetic(p0), "brake_heat": kinetic(p_final),
            "field_work_to_turn": -force*x_turn, "field_work_after_turn": force*x_turn,
            "conservation_residual": max_energy_error,
            "reference_coordinate_reunion": sol.t_events[1][0]}


def build_output():
    rng = np.random.default_rng(C["seed"])
    N = C["N_per_program"]
    # One commissioned set of biases shared by the reference and both routing arms.
    draws = rng.uniform(-C["uniform_common_halfwidth"], C["uniform_common_halfwidth"], 7)
    offset, dp, df, dw, dg, de, dx = draws
    angle = C["source_angle"] + offset
    unit_counts = rng.multinomial(N, source_weights(angle, False))
    intact = rng.multinomial(N, source_weights(angle, True))
    port, recoil = intact[1] + intact[3], intact[2] + intact[3]
    # Uniform permutation of the recoil bitstream with the port stream held fixed.
    # This is the exact overlap law conditional on the actual finite marginals.
    both = rng.hypergeometric(port, N-port, recoil)
    shuffled = np.array([N - port - recoil + both, port - both, recoil - both, both])
    ge, se = C["gate_efficiency"] + de, C["stage_efficiency"] + dx
    flights = [flight((C["momentum_base"] + category*C["momentum_pulse"])*(1+dp),
                      C["force"]*(1+df), C["ramsey_omega"]*(1+dw), C["decay_hazard"]*(1+dg))
               for category in range(3)]
    records = []
    for program, issued in (("unmarked", unit_counts), ("intact", intact), ("shuffled", shuffled)):
        for cell, n in enumerate(issued):
            port_bit, recoil_bit = cell % 2, cell // 2
            shuttle = flights[port_bit+recoil_bit]
            # Gate hardware is shared by both clocks. The stage can retain a
            # mechanical mark even when the reunion reader fails to acknowledge.
            cats, probs = [], []
            for stage_seen, ps in ((False,1-se),(True,se)):
                mark_bin = shuttle["encoder_bin"] if stage_seen else None
                cats.append((mark_bin, None, None))
                probs.append(ps * (1-ge))
                for bright in range(2):
                    pb = shuttle["ramsey"] if bright else 1-shuttle["ramsey"]
                    for alive in range(2):
                        pa = shuttle["survivor"] if alive else 1-shuttle["survivor"]
                        cats.append((mark_bin, bright, alive))
                        probs.append(ps * ge * pb * pa)
            for (mark_bin, bright, alive), count in zip(cats, rng.multinomial(n, probs)):
                records.append({"program":program, "port_bit":port_bit, "routed_recoil_bit":recoil_bit,
                                "stage_bin":mark_bin, "bright":bright, "alive":alive, "issues":int(count)})
    out = {"records": records, "flight_ledger": flights,
           "intact_source_joint": intact.tolist(), "unmarked_source_joint": unit_counts.tolist(),
           "shuffled_controller_joint": shuffled.tolist(),
           "common_calibration_offsets": dict(zip(C["common_calibrators"], draws.tolist()))}
    return out


if __name__ == "__main__":
    (HERE/"records.json").write_text(json.dumps(build_output(), indent=2) + "\n")
