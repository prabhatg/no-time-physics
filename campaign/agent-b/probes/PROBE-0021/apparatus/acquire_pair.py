"""Agent B · PROBE-0021 · sealed apparatus: matched pairs of holds between the two contacts and a Ramsey clock.

Usage: python3 acquire_pair.py commission HIDDEN.json DESIGN.json COMMISSIONING_OUT.json
       python3 acquire_pair.py held HIDDEN.json DESIGN.json COMMISSIONING.json JOINT_SEED_HEX PUBLIC_OUT.json SEALED_DIR

commission issues only what calibrates the instrument: reader commissioning, preparation, the two contacts and the
reference holds R0..R5.  held issues the eight pairs and their Ramsey readings; every random stream of the held
issues is seeded by JOINT_SEED_HEX, the SHA-256 of the two agents' opened seeds, and not by the hidden file's seed.

The apparatus is PROBE-0003's (acquire_hold.py; spinmodel.py, readers.py and acquire.py are unchanged copies).
Three things differ.  Holds come in eight pairs, named in the public file by pair label only.  The two holds
of a pair are issued in one interleaved block, so they share its arm-phase offset, drift and jitter.  And the echo
phase of a hold is driven by the hidden file's `echo_drive`, which is the signed Ramsey phase under the signed
law and a function of its magnitude alone under the rectified law; the Ramsey clock always reads the signed phase.
No duration and no field sign is written in the public file.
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

    held_seed = None

    def rng(self, name):
        """Held issues (pair blocks, Ramsey readings of the pairs, closing commissioning) draw from the joint seed."""
        if self.held_seed is not None and (name.startswith("pair:") or name.startswith("ramsey:H") or name == "commission:after"):
            key = "joint:" + name
            if key not in self._streams:
                words = [int.from_bytes(name.encode()[i:i + 4].ljust(4, b"\0"), "little") for i in range(0, len(name.encode()), 4)]
                self._streams[key] = np.random.Generator(np.random.PCG64(np.random.SeedSequence(entropy=self.held_seed, spawn_key=tuple(words))))
            return self._streams[key]
        return super().rng(name)

    def pair_block(self, name, drives):
        """Both members of a pair in ONE interleaved block: the issues of the two holds alternate at random and share
        the block's arm-phase offset, drift and jitter, so any block-level nuisance is common to the pair."""
        c = self.d["counts"]
        kinds = []
        for member in ("a", "b"):
            kinds += [(member + ":holdout", c["holdout_issued"], "bisector", "0", member), (member + ":quadrature", c["quadrature_issued"], "bisector", "+", member),
                      (member + ":monitor0", c["monitor_offset0"], "aligned", "0", member), (member + ":monitor+", c["monitor_quadrature"], "aligned", "+", member),
                      (member + ":monitor-", c["monitor_quadrature"], "aligned", "-", member)]
        rng = self.rng("pair:" + name)
        total = sum(k[1] for k in kinds)
        kind_of = np.repeat(np.arange(len(kinds)), [k[1] for k in kinds])
        rng.shuffle(kind_of)
        switch = (rng.random(total) < self.t["prep"]["switch_p1"]).astype(np.int8)
        arm = self.arm_phase(total, rng)
        mean = np.zeros(total)
        for i, k in enumerate(kinds):
            mean[kind_of == i] = drives[k[4]]
        phi = self.t["hold"]["rho"] * mean * (1 + self.t["hold"]["field_noise"] * rng.standard_normal(total))
        hb, hw = np.zeros((2, 5, 4, 2)), np.zeros((2, 5, 4, 2), dtype=complex)
        for s in (0, 1):
            c1, c2 = self.contacts(s)
            samples = [interferometer(self.J, c1, c2, p) for p in HARM]
            hb[s], hw[s] = harmonics([x[0] for x in samples]), harmonics([x[1] for x in samples])
        theta, offset = np.zeros(total), np.zeros(total)
        for i, (_, _, prep, off, _) in enumerate(kinds):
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
        out = {"a": {}, "b": {}}
        for i, k in enumerate(kinds):
            r = kind_of == i
            out[k[4]][k[0].split(":")[1]] = {"counts": [np.bincount(recorded[r & (switch == s)], minlength=9).tolist() for s in (0, 1)],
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


HEADER = {"lane": "PROBE-0021", "agent": "B", "kind": "raw prediction inputs; simulated apparatus, no laboratory data",
          "recorded_cell_order": ["bright/no_recoil", "bright/one_recoil", "bright/missing", "dark/no_recoil", "dark/one_recoil", "dark/missing",
                                  "missing/no_recoil", "missing/one_recoil", "missing/missing"],
          "ramsey_count_order": ["bright", "dark", "missing"], "switch_order": ["source axis 0", "source axis 1"]}


def commission(hidden_path, design_path, out_path):
    hidden, design = json.load(open(hidden_path)), json.load(open(design_path))
    app, c = HoldApparatus(hidden, design), design["counts"]
    public = dict(HEADER)
    public["commissioning"] = {"before": app.commissioning("before")}
    public["preparation"] = app.preparation()
    public["contact_calibration"] = app.contact_calibration()
    public["settings"], public["controls"] = {}, {}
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
    json.dump(public, open(out_path, "w"), indent=1)
    print("commissioning complete:", len(public["controls"]), "reference holds; no pair issued")


def held(hidden_path, design_path, commissioning_path, joint_seed_hex, public_path, sealed_dir):
    hidden, design = json.load(open(hidden_path)), json.load(open(design_path))
    app, c = HoldApparatus(hidden, design), design["counts"]
    app.held_seed = int(joint_seed_hex, 16)
    public = json.load(open(commissioning_path))
    assert not public["settings"], "the commissioning file already holds pairs"
    sealed_dir = pathlib.Path(sealed_dir)
    sealed_dir.mkdir(parents=True, exist_ok=True)
    public["pairs"], public["joint_seed_sha256_hex"] = hidden["pairs"], joint_seed_hex
    sealed, ledger = {"settings": {}}, {}
    for pair, members in sorted(hidden["pairs"].items()):
        both = app.pair_block(pair, {"a": hidden["settings"][members[0]]["echo_drive"], "b": hidden["settings"][members[1]]["echo_drive"]})
        for member, label in zip(("a", "b"), members):
            block, spec = both[member], hidden["settings"][label]
            public["settings"][label] = {
                "pair": pair, "issued": c["holdout_issued"], "quadrature_issued": c["quadrature_issued"],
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
    print("held issue complete:", len(public["settings"]), "holds in", len(public["pairs"]), "pairs; outcomes sealed")


if __name__ == "__main__":
    if sys.argv[1] == "commission":
        commission(*sys.argv[2:5])
    elif sys.argv[1] == "held":
        held(*sys.argv[2:8])
    else:
        sys.exit("first argument: commission or held")
