"""Agent B · PROBE-0003 · sealed apparatus: a calibrated hold between the two contacts and a Ramsey clock.

Usage: python3 acquire_hold.py HIDDEN.json DESIGN.json PUBLIC_OUT.json SEALED_DIR

Extends the PROBE-0001 apparatus (spinmodel.py, readers.py and acquire.py are unchanged copies).
During the hold the retained source and the probe precess in the same field.  Writing the hold phase
as phi = (omega_s - omega_p) * (integral of the field over the hold), every basis state with source
index n (m = J - n) acquires exp(i n phi) relative to m = J; the bypass arm sits in the same field.
The marker coupling is shuttered throughout, so the only "mark" is that phase.

The Ramsey clock is a separately prepared two-level system gated by the same hold.  Its phase is
phi_R = omega_R * (integral of the field) and its two quadratures are read on separate issues.
Shot-to-shot field noise multiplies both phases by (1 + xi), xi ~ N(0, field_noise), independently
per issue.  No duration is written anywhere: each hold is specified by its mean Ramsey phase.
"""
import json
import pathlib
import sys
import numpy as np

import spinmodel as sm
import readers
from acquire import Apparatus, OFFSETS

HARM = 2 * np.pi * np.arange(5) / 5


def harmonics(samples):
    """Coefficients (1, cos, sin, cos2, sin2) of a degree-2 trigonometric polynomial sampled at HARM."""
    samples = np.asarray(samples)
    out = [samples.mean(axis=0)]
    for k in (1, 2):
        out.append(2 * np.tensordot(np.cos(k * HARM), samples, axes=1) / 5)
        out.append(2 * np.tensordot(np.sin(k * HARM), samples, axes=1) / 5)
    return np.stack(out)


def basis(phi):
    return np.stack([np.ones_like(phi), np.cos(phi), np.sin(phi), np.cos(2 * phi), np.sin(2 * phi)], axis=-1)


def arms(J, c1, c2, phi, label_phase, probe, src):
    dim = int(round(2 * J + 1))
    lab = sm.labels(J)
    rows = np.exp(1j * phi * np.tile(np.arange(dim), 2))[:, None]
    start = sm.basis_state(J, probe, src)
    bypass = start * rows
    active = (c1 @ start) * rows
    if label_phase:
        active = sm.apply_label_phase(active, lab, label_phase)
    return bypass, c2 @ active


def interferometer(J, c1, c2, phi):
    lab = sm.labels(J)
    base, w = np.zeros((4, 2)), np.zeros((4, 2), dtype=complex)
    for k, (probe, src) in enumerate(sm.INITIAL):
        bypass, active = arms(J, c1, c2, phi, 0.0, probe, src)
        for rho in (0, 1):
            r = lab == rho
            base[k, rho] = (np.vdot(bypass[r], bypass[r]).real + np.vdot(active[r], active[r]).real) / 4
            w[k, rho] = np.vdot(bypass[r], active[r]) / 2
    return base, w


def single_arm(J, c1, c2, phi, label_phase):
    lab = sm.labels(J)
    out = np.zeros(4)
    for k, (probe, src) in enumerate(sm.INITIAL):
        _, active = arms(J, c1, c2, phi, label_phase, probe, src)
        out[k] = np.vdot(active[lab == 1], active[lab == 1]).real
    return out


class HoldApparatus(Apparatus):
    def shot_phase(self, mean_ramsey_phase, n, rng, echo=True):
        scale = self.t["hold"]["rho"] if echo else 1.0
        return scale * mean_ramsey_phase * (1 + self.t["hold"]["field_noise"] * rng.standard_normal(n))

    def hold_block(self, name, mean_ramsey_phase, kinds):
        rng = self.rng("hold:" + name)
        total = sum(k[1] for k in kinds)
        kind_of = np.repeat(np.arange(len(kinds)), [k[1] for k in kinds])
        rng.shuffle(kind_of)
        switch = (rng.random(total) < self.t["prep"]["switch_p1"]).astype(np.int8)
        arm = self.arm_phase(total, rng)
        phi = self.shot_phase(mean_ramsey_phase, total, rng)
        hb, hw = np.zeros((2, 5, 4, 2)), np.zeros((2, 5, 4, 2), dtype=complex)
        for s in (0, 1):
            c1, c2 = self.contacts(s)
            samples = [interferometer(self.J, c1, c2, p) for p in HARM]
            hb[s], hw[s] = harmonics([x[0] for x in samples]), harmonics([x[1] for x in samples])
        theta, offset = np.zeros(total), np.zeros(total)
        for i, (_, _, prep, off) in enumerate(kinds):
            r = kind_of == i
            theta[r] = self.theta(prep, switch[r], int(r.sum()), rng)
            offset[r] = OFFSETS[off]
        weights = sm.initial_weights(np.sin(theta / 2) ** 2, self.t["prep"]["depol"])
        bas = basis(phi)
        b = np.einsum("nh,nhkr,nk->nr", bas, hb[switch], weights)
        ww = np.einsum("nh,nhkr,nk->nr", bas, hw[switch], weights)
        swing = np.real(np.exp(1j * (arm + offset))[:, None] * ww)
        latent_p = np.stack([b[:, 0] + swing[:, 0], b[:, 0] - swing[:, 0], b[:, 1] + swing[:, 1], b[:, 1] - swing[:, 1]], axis=1)
        assert latent_p.min() > -1e-10 and abs(latent_p.sum(axis=1) - 1).max() < 1e-10
        recorded = readers.record(readers.sample_latent(latent_p.clip(min=0.0), rng), self.table, rng)
        out = {}
        for i, (kind, *_rest) in enumerate(kinds):
            r = kind_of == i
            out[kind] = {"counts": [np.bincount(recorded[r & (switch == s)], minlength=9).tolist() for s in (0, 1)],
                         "position": np.flatnonzero(r).astype(np.int32), "switch": switch[r], "recorded": recorded[r],
                         "latent_mean": latent_p[r].mean(axis=0).tolist()}
        return out

    def echo(self, name, mean_ramsey_phase):
        c = self.d["counts"]
        return self.hold_block(name, mean_ramsey_phase, [("holdout", c["holdout_issued"], "bisector", "0"), ("quadrature", c["quadrature_issued"], "bisector", "+"),
                                                         ("monitor0", c["monitor_offset0"], "aligned", "0"), ("monitor+", c["monitor_quadrature"], "aligned", "+"),
                                                         ("monitor-", c["monitor_quadrature"], "aligned", "-")])

    def kappa_scan_hold(self, name, mean_ramsey_phase):
        """Coherent-reference scan with the hold between the contacts ("on") and with zero hold ("off")."""
        rng = self.rng("kappa-hold:" + name)
        n = self.d["counts"]["reference_kappa_meter_per_phase"]
        nominal = [k * 2 * np.pi / self.d["kappa_meter_phase_points"] for k in range(self.d["kappa_meter_phase_points"])]
        sh = self.t["shifter"]
        out = {"chi_nominal_rad": nominal, "on": [], "off": []}
        for chi in nominal:
            actual = sh["chi0"] + (1 + sh["scale"]) * chi
            for key, mean in (("on", mean_ramsey_phase), ("off", 0.0)):
                switch = (rng.random(n) < self.t["prep"]["switch_p1"]).astype(int)
                phi = self.shot_phase(mean, n, rng)
                h = np.zeros((2, 5, 4))
                for s in (0, 1):
                    c1, c2 = self.contacts(s)
                    h[s] = harmonics([single_arm(self.J, c1, c2, p, actual) for p in HARM])
                theta = self.theta("antiparallel", switch, n, rng)
                weights = sm.initial_weights(np.sin(theta / 2) ** 2, self.t["prep"]["depol"])
                p_one = np.einsum("nh,nhk,nk->n", basis(phi), h[switch], weights)
                latent = np.where(rng.random(n) < p_one, 2, 0).astype(np.int8)
                out[key].append(np.bincount(readers.record(latent, self.table, rng), minlength=9).tolist())
        return out

    def ramsey(self, name, mean_ramsey_phase, n):
        """Two quadratures on separate issues: [bright, dark, missing] counts for cos and sin."""
        rng = self.rng("ramsey:" + name)
        r = self.t["hold"]["ramsey"]
        out = {}
        for key, shift in (("cos", 0.0), ("sin", -np.pi / 2)):
            phi = self.shot_phase(mean_ramsey_phase, n, rng, echo=False)
            bright = rng.random(n) < (1 + r["contrast"] * np.cos(phi + r["phase_offset"] + shift)) / 2
            seen = rng.random(n) >= r["missing"]
            out[key] = [int((bright & seen).sum()), int((~bright & seen).sum()), int((~seen).sum())]
        return out


def main(hidden_path, design_path, public_path, sealed_dir):
    hidden, design = json.load(open(hidden_path)), json.load(open(design_path))
    app = HoldApparatus(hidden, design)
    sealed_dir = pathlib.Path(sealed_dir)
    sealed_dir.mkdir(parents=True, exist_ok=True)
    c = design["counts"]
    public = {"lane": "PROBE-0003", "agent": "B", "kind": "raw prediction inputs; simulated apparatus, no laboratory data",
              "recorded_cell_order": ["bright/no_recoil", "bright/one_recoil", "bright/missing", "dark/no_recoil", "dark/one_recoil", "dark/missing",
                                      "missing/no_recoil", "missing/one_recoil", "missing/missing"],
              "ramsey_count_order": ["bright", "dark", "missing"], "switch_order": ["source axis 0", "source axis 1"]}
    public["commissioning"] = {"before": app.commissioning("before")}
    public["preparation"] = app.preparation()
    public["contact_calibration"] = app.contact_calibration()
    public["settings"], public["controls"] = {}, {}
    sealed, ledger = {"settings": {}}, {}
    for label, spec in sorted(hidden["reference_holds"].items()):
        block = app.echo(label, spec["ramsey_phase"])
        public["controls"][label] = {
            "role": "reference hold, unblinded calibration", "issued": c["holdout_issued"], "quadrature_issued": c["quadrature_issued"],
            "preparation": "bisector", "contacts": [True, True], "marker": "shuttered",
            "holdout_switch_counts": [int((block["holdout"]["switch"] == s).sum()) for s in (0, 1)],
            "quadrature_switch_counts": [int((block["quadrature"]["switch"] == s).sum()) for s in (0, 1)],
            "monitor": {k: block[k]["counts"] for k in ("monitor0", "monitor+", "monitor-")},
            "holdout_counts_by_switch": block["holdout"]["counts"], "quadrature_counts_by_switch": block["quadrature"]["counts"],
            "ramsey": app.ramsey(label, spec["ramsey_phase"], c["reference_ramsey_per_quadrature"]),
            "kappa_meter": app.kappa_scan_hold(label, spec["ramsey_phase"])}
    for label, spec in sorted(hidden["settings"].items()):
        block = app.echo(label, spec["ramsey_phase"])
        public["settings"][label] = {
            "issued": c["holdout_issued"], "quadrature_issued": c["quadrature_issued"],
            "holdout_switch_counts": [int((block["holdout"]["switch"] == s).sum()) for s in (0, 1)],
            "quadrature_switch_counts": [int((block["quadrature"]["switch"] == s).sum()) for s in (0, 1)],
            "monitor": {k: block[k]["counts"] for k in ("monitor0", "monitor+", "monitor-")},
            "ramsey": app.ramsey(label, spec["ramsey_phase"], c["ramsey_per_quadrature"])}
        sealed["settings"][label] = {"holdout_counts_by_switch": block["holdout"]["counts"], "latent_mean": block["holdout"]["latent_mean"],
                                     "quadrature_counts_by_switch": block["quadrature"]["counts"], "quadrature_latent_mean": block["quadrature"]["latent_mean"]}
        for kind in ("holdout", "quadrature"):
            for field in ("position", "switch", "recorded"):
                ledger["%s_%s_%s" % (label, kind, field)] = block[kind][field]
    public["commissioning"]["after"] = app.commissioning("after")
    json.dump(public, open(public_path, "w"), indent=1)
    json.dump(sealed, open(sealed_dir / "outcomes.json", "w"), indent=1)
    np.savez_compressed(sealed_dir / "ledger.npz", **ledger)
    print("acquisition complete:", len(public["settings"]), "blinded holds,", len(public["controls"]), "reference holds; holdout outcomes sealed")


if __name__ == "__main__":
    main(*sys.argv[1:5])
