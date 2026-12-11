"""PROBE-0031 · stage 2 helper.  Turns inputs/transcriptions.json into inputs/readings.json.  Standard library only.
Conversions: a width printed as an equivalent lifetime t is W = 1/(2 pi t) with the same fractional uncertainty;
statistical and systematic parts are added in quadrature; the pion's total width is hbar over the authors' own
lifetime (their conversion carries the measured branching fraction), with the fractional uncertainty of the width;
a dephasing time T2 is W = 1/(pi T2); the tantalum row uses the paper's own ratio of observed to natural width.
Usage: python3 transcribe.py inputs/transcriptions.json inputs/admissions.json inputs/readings.json"""
import json, math, sys
HBAR = 6.582119569e-16
q = lambda *a: math.sqrt(sum(x * x for x in a))
t = json.load(open(sys.argv[1])); adm = json.load(open(sys.argv[2]))["states"]
def row(i, sector, role, kind="frequency", **k):
    r = dict(id=i, sector=sector, role=role, kind=kind, W_hz=None, sigma_W_hz=None, T_s=None, sigma_T_s=None, rho_wt=adm.get(i, {}).get("rho_wt", 0.0), G_ev=None, sigma_G_ev=None); r.update(k); return r
R = []
a = t["A1"]; tw, sw = a["width_printed_as_lifetime_ns"]; W = 1 / (2 * math.pi * tw * 1e-9)
R.append(row("A1", "atoms", "primary", W_hz=W, sigma_W_hz=W * sw / tw, T_s=a["lifetime_ns"][0] * 1e-9, sigma_T_s=a["lifetime_ns"][1] * 1e-9))
R.append(row("A2", "atoms", "primary"))
a = t["A3"]; R.append(row("A3", "atoms", "primary", W_hz=a["width_mhz"][0] * 1e6, sigma_W_hz=a["width_mhz"][1] * 1e6, T_s=a["lifetime_ns"][0] * 1e-9, sigma_T_s=a["lifetime_ns"][1] * 1e-9))
a = t["A4"]; R.append(row("A4", "atoms", "unresolved_broadening", W_hz=a["width_khz"][0] * 1e3, sigma_W_hz=a["width_khz"][1] * 1e3, T_s=a["lifetime_us"][0] * 1e-6, sigma_T_s=a["lifetime_us"][1] * 1e-6))
R.append(row("N1", "nuclei", "primary"))
R.append(row("N2", "nuclei", "unresolved_broadening"))
a = t["N3"]; T = a["half_life_used_by_paper_us"] * 1e-6 / math.log(2); R.append(row("N3", "nuclei", "unresolved_broadening", W_hz=(a["observed_width_mm_s"] / a["paper_natural_width_mm_s"]) / (2 * math.pi * T), T_s=T))
a = t["P1"]; g, s1, s2 = a["partial_width_ev"]; G = HBAR / (a["authors_lifetime_1e-17_s"][0] * 1e-17); l = a["lifetime_1e-17_s"]
R.append(row("P1", "particles", "energy", kind="energy", G_ev=G, sigma_G_ev=G * q(s1, s2) / g, T_s=l[0] * 1e-17, sigma_T_s=q(l[1], l[2]) * 1e-17))
a = t["C1"]; R.append(row("C1", "atoms", "control", W_hz=1 / (math.pi * a["T2_ps"] * 1e-12), T_s=a["T1_ps"] * 1e-12))
R.append(row("C2", "nuclei", "control"))
json.dump(dict(what="readings for the frozen scorer; built by transcribe.py from transcriptions.json", readings=R), open(sys.argv[3], "w"), indent=1)
print(len(R), "rows")
