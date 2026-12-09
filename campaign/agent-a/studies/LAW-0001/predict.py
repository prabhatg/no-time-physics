"""LAW-0001 reduced-sector forecast. This program does not read simulation output."""
import json
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
D = json.loads((HERE / "design.json").read_text())
U = D["nuisance"]
CASES = D["case_order"]
MODELS = ["coherent", "fixed"]


def gram_norm(left, right, kappa):
    """Squared norm of left*u + right*v with <u|v> = kappa."""
    return abs(left)**2 + abs(right)**2 + 2 * (left.conj() * right * kappa).real


def contact(delta):
    phase = np.exp(1j * delta)
    return (1 + 2*phase)/3, np.sqrt(2)*(1-phase)/3, (2+phase)/3


def sector_table(q, delta1, delta2, phase, kappa):
    """Order of true axes: port (+,-), recoil (0,+1)."""
    a1, b1, _ = contact(delta1)
    a2, b2, d2 = contact(delta2)
    arm = np.exp(1j*phase)
    u0, v0 = arm*a1*a2, arm*b1*b2
    u1, v1 = arm*a1*b2, arm*b1*d2
    recoil_cell = q*gram_norm(u1, v1, kappa)/4
    def no_recoil(sign):
        return ((1-q)*abs(1 + sign*arm)**2 +
                q*gram_norm(1 + sign*u0, sign*v0, kappa))/4
    return np.stack([no_recoil(1), recoil_cell, no_recoil(-1), recoil_cell], axis=-1)


def response(miss, flip):
    return np.stack([(1-miss)*(1-flip), (1-miss)*flip, miss,
                     (1-miss)*flip, (1-miss)*(1-flip), miss], axis=-1).reshape(-1, 2, 3)


def predictive_outputs(rng, size, model, nominal=False):
    """One draw per replicated *experiment*, shared across all settings when specified."""
    def normal(*extra):
        shape = (size, *extra)
        return np.zeros(shape) if nominal else rng.standard_normal(shape)
    # A mixture of equal and independent electronics errors reproduces the shared loading.
    detector_nominal = np.array([D["port_miss"], D["recoil_miss"],
                                 D["port_flip_given_return"], D["recoil_flip_given_return"]])
    loading = U["electronics_common_loading"]
    det = detector_nominal + np.array(U["effective_detector_sd"])*(
        loading * normal(1) + np.sqrt(1-loading**2) * normal(4))
    det = np.clip(det, 0, 1)
    rp = response(det[:,0], det[:,2])
    rr = response(det[:,1], det[:,3])
    joint_flip = np.sin(U["joint_flip_rotation_sd_rad"] * normal()/2)**2
    shared_delta = np.pi + U["shared_sector_offset_sd_rad"] * normal()
    per_contact = U["each_contact_sector_sd_rad"] * normal(2)
    per_switch = U["each_contact_switch_sd_rad"] * normal(2,2)
    upper = U["each_upper_phase_sd_rad"] * normal(2)
    phase = U["shared_recombination_sd_rad"] * normal() + upper.sum(axis=1)
    even_angle = U["symmetric_axis_sd_rad"]*normal()
    odd_angle = U["antisymmetric_probe_sd_rad"]*normal()
    angle_rms = 0.0 if nominal else U["angle_spread_rms_rad"]
    polarization = np.cos(U["impure_spin_rotation_sd_rad"]*normal())
    switch_prob = 1/(1 + np.exp(-U["switch_logodds_sd"]*normal()))
    common_marker_angle = U["marker_angle_shared_sd_rad"]*normal()
    common_marker_phase = U["marker_phase_shared_sd_rad"]*normal()
    setting_angle = U["marker_angle_each_sd_rad"]*normal(3)
    setting_phase = U["marker_phase_each_sd_rad"]*normal(3)
    physical, observed = [], []
    for i, name in enumerate(CASES):
        marker_index = min(i, 2)
        if model == "fixed":
            kappa = np.zeros(size, dtype=complex)
        elif name == "inert04":
            kappa = np.ones(size, dtype=complex)
        else:
            scale = (np.arccos(D["case_marker_real"][i]) + common_marker_angle +
                     setting_angle[:,marker_index])
            kappa = np.cos(scale)*np.exp(1j*(common_marker_phase + setting_phase[:,marker_index]))
        table = np.zeros((size,4))
        for j, sign in enumerate([1,-1]):
            angle = D["case_probe_polar_angle_from_source_rad"][i] + even_angle + sign*odd_angle
            q = (1-polarization*np.cos(angle)*np.exp(-angle_rms**2/2))/2
            probs = sector_table(q, shared_delta+per_contact[:,0]+per_switch[:,0,j],
                                 shared_delta+per_contact[:,1]+per_switch[:,1,j], phase, kappa)
            weight = switch_prob if j == 0 else 1-switch_prob
            table += weight[:,None]*probs
        table = np.maximum(table,0)
        if not np.allclose(table.sum(axis=1), 1, atol=1e-12, rtol=0):
            raise ArithmeticError("reduced-sector probability sum failed")
        true = table.reshape(size, 2, 2)
        # A calibrated, residual electronics pulse flips both binary labels before readout.
        coupled = (1-joint_flip[:,None,None])*true + joint_flip[:,None,None]*true[:,::-1,::-1]
        measured = np.einsum("npr,npi,nrj->nij", coupled, rp, rr, optimize=True)
        physical.append(true)
        observed.append(measured)
    return np.stack(physical,axis=1), np.stack(observed,axis=1)


def acquired_frequencies(rng, count, model):
    _, p = predictive_outputs(rng, count, model)
    shape = (count, len(CASES), 9)
    frequencies = rng.multinomial(D["per_case_issues"], p.reshape(shape))/D["per_case_issues"]
    return frequencies


def corrected_marginals(frequencies):
    """Linear unbiased central-response port and recoil fractions on issued denominator."""
    f = frequencies.reshape(-1,len(CASES),3,3)
    port_dark = f[:,:,1,:].sum(axis=2)
    recoil_one = f[:,:,:,1].sum(axis=2)
    def invert(frequency, miss, flip):
        return (frequency/(1-miss) - flip)/(1-2*flip)
    dark = invert(port_dark, D["port_miss"], D["port_flip_given_return"])
    recoil = invert(recoil_one, D["recoil_miss"], D["recoil_flip_given_return"])
    return np.stack([dark,recoil], axis=-1)


def selected_features(frequencies, case=None):
    selected = frequencies if case is None else frequencies[:,case:case+1,:]
    # The ninth frequency is fixed by normalization. All nine counts enter this simplex.
    return selected[:,:,:8].reshape(len(frequencies),-1)


def quadratic(rows, center, inverse):
    r = rows-center
    return np.einsum("ij,jk,ik->i",r,inverse,r,optimize=True)


def summarize(model):
    def generator(stage):
        return np.random.Generator(np.random.PCG64(D["seeds"][f"{model}_{stage}"]))
    train = acquired_frequencies(generator("training"), D["train_replicates"], model)
    test = acquired_frequencies(generator("predictive"), D["predictive_replicates"], model)
    corrected = corrected_marginals(train).reshape(len(train),-1)
    output = {"regions":{},
              "corrected_port_recoil_order":[f"{n}:{obs}" for n in CASES for obs in ("dark","one")],
              "corrected_predictive_covariance": np.cov(corrected,rowvar=False).tolist(),
              "corrected_standard_errors": corrected.std(axis=0,ddof=1).tolist()}
    for i, label in [(None,"all")] + list(enumerate(CASES)):
        a = selected_features(train,i)
        center = a.mean(axis=0)
        cov = np.cov(a,rowvar=False)
        inv = np.linalg.inv(cov)
        scores = quadratic(selected_features(test,i),center,inv)
        # Order statistic k of m independent calibration replicates. For continuous scores
        # P(future > k-th)=(m+1-k)/(m+1); ties handled conservatively by strict rejection.
        rank = int(np.ceil((1-D["family_alpha"])*(len(scores)+1)))
        threshold = float(np.partition(scores,rank-1)[rank-1])
        output["regions"][label] = {"mean":center.tolist(),"covariance":cov.tolist(),
                                   "threshold":threshold,"calibration_rank":rank}
    true, obs = predictive_outputs(None, 1, model, nominal=True)
    output["central"] = {name: {"physical_port_by_recoil":true[0,i].tolist(),
                               "observed_port_by_recoil":obs[0,i].tolist()}
                         for i,name in enumerate(CASES)}
    return output


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    args=parser.parse_args()
    args.out.write_text(json.dumps({m:summarize(m) for m in MODELS},indent=2,allow_nan=False)+"\n")
