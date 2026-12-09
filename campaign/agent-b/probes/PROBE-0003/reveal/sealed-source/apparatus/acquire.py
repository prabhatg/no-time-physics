"""Agent B · PROBE-0001 · sealed apparatus, issued-trial acquisition.

Usage: python3 acquire.py HIDDEN.json DESIGN.json PUBLIC_OUT.json SEALED_DIR

Reads the hidden truth and the public design, issues every calibration and holdout trial,
and writes
  PUBLIC_OUT.json        raw calibration counts (prediction inputs) and full control outcomes
  SEALED_DIR/outcomes.json, SEALED_DIR/ledger.npz   holdout records for the blinded settings
Nothing about blinded holdout outcomes is printed or written to PUBLIC_OUT.json.
"""
import json
import sys
import pathlib
import numpy as np
from scipy.signal import lfilter

import spinmodel as sm
import readers

HALF_PI = np.pi / 2
OFFSETS = {"0": 0.0, "+": HALF_PI, "-": -HALF_PI}


class Apparatus:
    def __init__(self, hidden, design):
        self.h = hidden
        self.d = design
        self.t = hidden["truth"]
        self.J = hidden["J"]
        self.table = readers.response_matrix(self.t["reader"])
        self.root = np.random.SeedSequence(int(hidden["seed"]))
        self.dim = int(round(2 * self.J + 1))
        self.identity = np.eye(2 * self.dim, dtype=complex)
        self._streams = {}

    def rng(self, name):
        """Independent named stream; the name fixes the stream regardless of call order."""
        if name not in self._streams:
            key = [int.from_bytes(name.encode()[i:i + 4].ljust(4, b"\0"), "little") for i in range(0, len(name.encode()), 4)]
            self._streams[name] = np.random.Generator(np.random.PCG64(np.random.SeedSequence(entropy=int(self.h["seed"]), spawn_key=tuple(key))))
        return self._streams[name]

    # ---- hardware pieces -------------------------------------------------
    def contacts(self, switch, use=(True, True)):
        out = []
        for k in (0, 1):
            if use[k]:
                up = self.t["contacts"]["upper"][k][switch]
                low = np.pi + self.t["contacts"]["lower_minus_pi"][k][switch]
                out.append(sm.contact(self.J, up, low))
            else:
                out.append(self.identity)
        return out

    def marker_variants(self, spec):
        """List of (marker unitaries or None, label phase, arm kick) drawn with equal
        probability on each issue.  A classical +/- kick is the only two-variant marker."""
        if spec is None:
            return [(None, 0.0, 0.0)]
        comp = self.t["compensator"] if spec.get("compensator") else 0.0
        signs = (1.0, -1.0) if spec.get("mixture") else (1.0,)
        return [(sm.marker_unitaries(spec["eta"], s * spec["phi"]), comp, spec.get("arm_kick", 0.0)) for s in signs]

    def theta(self, prep, switch, n, rng):
        centre = np.asarray(self.t["prep"][prep + "_theta"])[switch]
        return centre + self.t["prep"]["spread_rms"] * rng.standard_normal(n)

    def arm_phase(self, n, rng):
        p = self.t["phase"]
        rho = np.exp(-1.0 / p["drift_tau"])
        drive = np.sqrt(1 - rho * rho) * p["drift_rms"] * rng.standard_normal(n)
        start = p["drift_rms"] * rng.standard_normal()
        drift = lfilter([1.0], [1.0, -rho], drive, zi=[rho * start])[0]
        return p["offset_sd"] * rng.standard_normal() + drift + p["jitter_rms"] * rng.standard_normal(n)

    # ---- one interleaved interferometer block ----------------------------
    def interferometer_block(self, name, kinds, marker_spec, use=(True, True)):
        """kinds: list of (kind name, issued, prep, offset key).  Returns counts[kind][switch] (9,),
        plus per-kind per-trial arrays for kinds flagged in self.keep."""
        rng = self.rng("block:" + name)
        total = sum(k[1] for k in kinds)
        kind_of = np.repeat(np.arange(len(kinds)), [k[1] for k in kinds])
        rng.shuffle(kind_of)
        switch = (rng.random(total) < self.t["prep"]["switch_p1"]).astype(np.int8)
        phase = self.arm_phase(total, rng)
        variants = self.marker_variants(marker_spec)
        variant = rng.integers(0, len(variants), total) if len(variants) > 1 else np.zeros(total, dtype=int)
        base = np.zeros((len(variants), 2, 4, 2))
        w = np.zeros((len(variants), 2, 4, 2), dtype=complex)
        for v, (unitaries, label_phase, kick) in enumerate(variants):
            for s in (0, 1):
                c1, c2 = self.contacts(s, use)
                base[v, s], w[v, s] = sm.interferometer_coefficients(self.J, c1, c2, unitaries, label_phase, kick)
        theta = np.zeros(total)
        offset = np.zeros(total)
        for i, (_, _, prep, off) in enumerate(kinds):
            rows = kind_of == i
            theta[rows] = self.theta(prep, switch[rows], int(rows.sum()), rng)
            offset[rows] = OFFSETS[off]
        weights = sm.initial_weights(np.sin(theta / 2) ** 2, self.t["prep"]["depol"])  # (n, 4)
        b = np.einsum("nk,nkr->nr", weights, base[variant, switch])
        ww = np.einsum("nk,nkr->nr", weights, w[variant, switch])
        swing = np.real(np.exp(1j * (phase + offset))[:, None] * ww)
        latent_p = np.stack([b[:, 0] + swing[:, 0], b[:, 0] - swing[:, 0], b[:, 1] + swing[:, 1], b[:, 1] - swing[:, 1]], axis=1)
        assert latent_p.min() > -1e-12 and abs(latent_p.sum(axis=1) - 1).max() < 1e-12
        latent_p = latent_p.clip(min=0.0)
        recorded = readers.record(readers.sample_latent(latent_p, rng), self.table, rng)
        out = {}
        for i, (kind, _, _, _) in enumerate(kinds):
            rows = kind_of == i
            out[kind] = {
                "counts": [np.bincount(recorded[rows & (switch == s)], minlength=9).tolist() for s in (0, 1)],
                "position": np.flatnonzero(rows).astype(np.int32),
                "switch": switch[rows],
                "recorded": recorded[rows],
                "latent_mean": latent_p[rows].mean(axis=0).tolist(),
            }
        return out

    # ---- coherent-reference (kappa-meter) scan ----------------------------
    def kappa_scan(self, name, marker_spec):
        """Single-arm routing, antiparallel preparation, recoil reader; the calibrated
        source rotation multiplies the recoiled label by exp(i chi)."""
        rng = self.rng("kappa:" + name)
        n = self.d["counts"]["kappa_meter_per_phase"]
        nominal = [k * 2 * np.pi / self.d["kappa_meter_phase_points"] for k in range(self.d["kappa_meter_phase_points"])]
        sh = self.t["shifter"]
        out = {"chi_nominal_rad": nominal, "on": [], "off": []}
        for chi in nominal:
            actual = sh["chi0"] + (1 + sh["scale"]) * chi
            for key, spec in (("on", marker_spec), ("off", None)):
                switch = (rng.random(n) < self.t["prep"]["switch_p1"]).astype(int)
                variants = self.marker_variants(spec)
                variant = rng.integers(0, len(variants), n) if len(variants) > 1 else np.zeros(n, dtype=int)
                recoil = np.zeros((len(variants), 2, 4))
                for v, (unitaries, label_phase, _) in enumerate(variants):
                    for s in (0, 1):
                        c1, c2 = self.contacts(s)
                        recoil[v, s] = sm.single_arm_recoil(self.J, c1, c2, unitaries, label_phase + actual)
                theta = self.theta("antiparallel", switch, n, rng)
                weights = sm.initial_weights(np.sin(theta / 2) ** 2, self.t["prep"]["depol"])
                p_one = np.einsum("nk,nk->n", weights, recoil[variant, switch])
                latent = np.where(rng.random(n) < p_one, 2, 0).astype(np.int8)  # (+,1) or (+,0)
                out[key].append(np.bincount(readers.record(latent, self.table, rng), minlength=9).tolist())
        return out

    # ---- pointer tomography ("original calibration") ----------------------
    def tomography(self, name, marker_spec):
        rng = self.rng("tomo:" + name)
        n = self.d["counts"]["tomography_per_basis"]
        eta = 0.0 if marker_spec is None else marker_spec["eta"]
        u = np.array([0.0, 0.0, 1.0])
        v = np.array([np.sin(2 * eta), 0.0, np.cos(2 * eta)])  # the conditional phase leaves the ray unchanged
        fidelity = self.t["label1_prep_fidelity"]
        bloch = {"label0": u, "label1": fidelity * v + (1 - fidelity) * u}
        return {lab: {axis: [int(rng.binomial(n, (1 + vec[i]) / 2)), n] for i, axis in enumerate("XYZ")} for lab, vec in bloch.items()}

    # ---- everything -------------------------------------------------------
    def commissioning(self, name):
        rng = self.rng("commission:" + name)
        n = self.d["counts"]["commissioning_per_truth_cell"]
        return {"truth_order": ["+0", "-0", "+1", "-1"],
                "counts": [np.bincount(readers.record(np.full(n, c, dtype=np.int8), self.table, rng), minlength=9).tolist() for c in range(4)]}

    def preparation(self):
        rng = self.rng("preparation")
        c = self.d["counts"]
        out = {}
        for prep, n in (("bisector", c["analyzer_bisector"]), ("antiparallel", c["analyzer_antiparallel"]), ("aligned", c["analyzer_aligned"])):
            switch = (rng.random(n) < self.t["prep"]["switch_p1"]).astype(int)
            q = np.sin(self.theta(prep, switch, n, rng) / 2) ** 2
            down = rng.random(n) < q
            out[prep] = {"down_by_switch": [int(down[switch == s].sum()) for s in (0, 1)], "issued_by_switch": [int((switch == s).sum()) for s in (0, 1)]}
        block = self.interferometer_block("bare-source", [("bare", c["bare_source"], "aligned", "0")], None, use=(False, False))
        out["bare_source_counts_by_switch"] = block["bare"]["counts"]
        return out

    def contact_calibration(self):
        c = self.d["counts"]
        out = {}
        for k in (0, 1):
            use = (k == 0, k == 1)
            kinds = [("antiparallel" + o, c["contact_antiparallel_per_offset"], "antiparallel", o) for o in "0+-"]
            kinds += [("monitor" + o, c["contact_monitor_per_offset"], "aligned", o) for o in "0+-"]
            block = self.interferometer_block("contact%d" % (k + 1), kinds, None, use=use)
            out["contact%d" % (k + 1)] = {kind: block[kind]["counts"] for kind, *_ in kinds}
        return out

    def echo_block(self, name, marker_spec, holdout_prep="bisector", use=(True, True)):
        c = self.d["counts"]
        kinds = [("holdout", c["holdout_issued"], holdout_prep, "0"),
                 ("quadrature", c["quadrature_issued"], holdout_prep, "+"),
                 ("monitor0", c["monitor_offset0"], "aligned", "0"),
                 ("monitor+", c["monitor_quadrature"], "aligned", "+"),
                 ("monitor-", c["monitor_quadrature"], "aligned", "-")]
        return self.interferometer_block("echo:" + name, kinds, marker_spec, use=use)


def main(hidden_path, design_path, public_path, sealed_dir):
    hidden = json.loads(pathlib.Path(hidden_path).read_text())
    design = json.loads(pathlib.Path(design_path).read_text())
    app = Apparatus(hidden, design)
    sealed_dir = pathlib.Path(sealed_dir)
    sealed_dir.mkdir(parents=True, exist_ok=True)
    public = {"lane": "PROBE-0001", "agent": "B", "kind": "raw prediction inputs; simulated apparatus, no laboratory data",
              "recorded_cell_order": ["bright/no_recoil", "bright/one_recoil", "bright/missing", "dark/no_recoil", "dark/one_recoil", "dark/missing", "missing/no_recoil", "missing/one_recoil", "missing/missing"],
              "switch_order": ["source axis 0", "source axis 1"]}
    public["commissioning"] = {"before": app.commissioning("before")}
    public["preparation"] = app.preparation()
    public["contact_calibration"] = app.contact_calibration()
    public["settings"] = {}
    sealed = {"settings": {}}
    ledger = {}
    for label in sorted(hidden["settings"]):
        spec = hidden["settings"][label]
        block = app.echo_block(label, spec)
        public["settings"][label] = {
            "issued": design["counts"]["holdout_issued"],
            "holdout_switch_counts": [int((block["holdout"]["switch"] == s).sum()) for s in (0, 1)],
            "quadrature_issued": design["counts"]["quadrature_issued"],
            "quadrature_switch_counts": [int((block["quadrature"]["switch"] == s).sum()) for s in (0, 1)],
            "tomography": app.tomography(label, spec),
            "kappa_meter": app.kappa_scan(label, spec),
            "monitor": {k: block[k]["counts"] for k in ("monitor0", "monitor+", "monitor-")},
        }
        sealed["settings"][label] = {"holdout_counts_by_switch": block["holdout"]["counts"], "latent_mean": block["holdout"]["latent_mean"],
                                     "quadrature_counts_by_switch": block["quadrature"]["counts"], "quadrature_latent_mean": block["quadrature"]["latent_mean"]}
        for kind in ("holdout", "quadrature"):
            for field in ("position", "switch", "recorded"):
                ledger["%s_%s_%s" % (label, kind, field)] = block[kind][field]
    public["controls"] = {}
    for label, spec in sorted(hidden["controls"].items()):
        use = tuple(spec.get("contacts", [True, True]))
        marker = spec.get("marker")
        block = app.echo_block(label, marker, holdout_prep=spec["prep"], use=use)
        entry = {"issued": design["counts"]["holdout_issued"], "description": spec["description"],
                 "preparation": spec["prep"], "contacts": list(use), "marker": "shuttered" if marker is None else "orthogonal-pointer hardware, no added phase",
                 "holdout_switch_counts": [int((block["holdout"]["switch"] == s).sum()) for s in (0, 1)],
                 "quadrature_switch_counts": [int((block["quadrature"]["switch"] == s).sum()) for s in (0, 1)],
                 "monitor": {k: block[k]["counts"] for k in ("monitor0", "monitor+", "monitor-")},
                 "holdout_counts_by_switch": block["holdout"]["counts"],
                 "quadrature_counts_by_switch": block["quadrature"]["counts"]}
        if marker is not None:
            entry["tomography"] = app.tomography(label, marker)
            entry["kappa_meter"] = app.kappa_scan(label, marker)
        public["controls"][label] = entry
    public["commissioning"]["after"] = app.commissioning("after")
    pathlib.Path(public_path).write_text(json.dumps(public, indent=1) + "\n")
    (sealed_dir / "outcomes.json").write_text(json.dumps(sealed, indent=1) + "\n")
    np.savez_compressed(sealed_dir / "ledger.npz", **ledger)
    print("acquisition complete:", len(public["settings"]), "blinded settings,", len(public["controls"]), "controls; holdout outcomes sealed")


if __name__ == "__main__":
    main(*sys.argv[1:5])
