"""PROBE-0028 · the scorer.  Standard library only.  Frozen before any drag reading is transcribed.
Usage: python3 score.py <design.json> <readings.json> <score.json>

Each reading is one published, signed, dimensionless drag coefficient A_obs with a standard uncertainty.  The model is
    A = a0 - kappa*a1 - g*a2        kappa = (c/C)^2, C the invariant speed of the composition rule; g weights dispersion.
Claim under test: kappa = 1 and g = 1 for every medium, colour and apparatus.  With n the phase index at rest,
d = lambda dn/dlambda and n_ext the index of a resting exterior:
    class F  fluid in a fixed tube, or a plate moving in its own plane (lab frequency fixed):  a0 = n^2,      a1 = 1,   a2 = n d
    class R  rod or slab moving along the beam with its own faces:                             a0 = n_ext n,  a1 = 1,   a2 = n_ext d
    class T  transverse displacement of a narrow-band beam (secondary, never pooled):          a0 = n,        a1 = 1/n, a2 = d
    class D  any instrument whose mapping is written out in the reading: {"a0":..,"a1":..,"a2":..,"swap_g":..,"dA_dn":..}
The scorer evaluates n and d from calibration/index.py; a reading never supplies its own prediction."""
import json, math, pathlib, statistics, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "calibration"))
import index


# ---------- small linear algebra ----------
def inverse(M):
    n = len(M); A = [list(map(float, r)) + [1.0 if i == j else 0.0 for j in range(n)] for i, r in enumerate(M)]; logdet = 0.0
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(A[r][i])); A[i], A[p] = A[p], A[i]; d = A[i][i]
        if d == 0.0: raise ZeroDivisionError("singular")
        logdet += math.log(abs(d)); A[i] = [x / d for x in A[i]]
        for r in range(n):
            if r != i and A[r][i] != 0.0:
                f = A[r][i]; A[r] = [x - f * z for x, z in zip(A[r], A[i])]
    return [r[n:] for r in A], logdet


def gls(X, y, C):
    """Returns estimates, covariance, chi-square and degrees of freedom for y = X b with covariance C."""
    Ci, _ = inverse(C); n, k = len(y), len(X[0])
    XtCi = [[sum(X[r][a] * Ci[r][c] for r in range(n)) for c in range(n)] for a in range(k)]
    N = [[sum(XtCi[a][c] * X[c][b] for c in range(n)) for b in range(k)] for a in range(k)]
    cov, _ = inverse(N); v = [sum(XtCi[a][c] * y[c] for c in range(n)) for a in range(k)]
    b = [sum(cov[a][j] * v[j] for j in range(k)) for a in range(k)]
    r = [y[i] - sum(X[i][a] * b[a] for a in range(k)) for i in range(n)]
    chi2 = sum(r[i] * Ci[i][j] * r[j] for i in range(n) for j in range(n))
    return b, cov, chi2, n - k


def logpdf(r, C):
    Ci, logdet = inverse(C); n = len(r)
    return -0.5 * sum(r[i] * Ci[i][j] * r[j] for i in range(n) for j in range(n)) - 0.5 * (n * math.log(2 * math.pi) + logdet)


# ---------- the reading model ----------
def coefficients(rd, overrides=None):
    """Index, dispersion and the linear coefficients of one reading.  overrides can change the calibration (sensitivities)."""
    o = overrides or {}; spec = dict(rd["medium"]); spec.update(o.get("medium", {}).get(spec["source"], {}))
    if "water_dt" in o and spec["source"] == "water": spec["t_c"] = spec.get("t_c", 18.0) + o["water_dt"]
    f, sig_n = index.medium(spec); lam = rd["lam_um"]; n = f(lam); d = index.dispersion(f, lam)
    ext = {"source": "vacuum"} if o.get("exterior_vacuum") else rd.get("exterior", {"source": "air", "t_c": 20.0})
    n_ext = index.medium(ext)[0](lam); c = rd["class"]
    if c == "F": a0, a1, a2, swap, J = n * n, 1.0, n * d, n_ext / n, 2 * n
    elif c == "R": a0, a1, a2, swap, J = n_ext * n, 1.0, n_ext * d, n / n_ext, n_ext
    elif c == "T": a0, a1, a2, swap, J = n, 1.0 / n, d, None, 1.0 + 1.0 / (n * n)
    elif c == "D":
        m = rd["map"]; env = dict(n=n, d=d, n_g=n - d, n_ext=n_ext, sin=math.sin, cos=math.cos, tan=math.tan, sqrt=math.sqrt, pi=math.pi, **m.get("constants", {}))
        a0, a1, a2 = (eval(m[k], {"__builtins__": {}}, env) for k in ("a0", "a1", "a2"))          # expressions written by Agent B from the method section
        swap = eval(m["swap_g"], {"__builtins__": {}}, env) if m.get("swap_g") else None; J = eval(m.get("dA_dn", "2*n"), {"__builtins__": {}}, env)
    else: raise ValueError(c)
    return dict(n=n, d=d, n_g=n - d, n_ext=n_ext, a0=a0, a1=a1, a2=a2, swap_g=swap, dA_dn=J, sigma_n=sig_n, medium_key=json.dumps(spec, sort_keys=True))


def A_model(c, kappa=1.0, g=1.0):
    return c["a0"] - kappa * c["a1"] - g * c["a2"]


def sigma_of(rd, widen):
    s = rd.get("sigma_A")
    if s is None: return None
    if rd.get("sigma_label") == "probable": s = s / 0.6745
    if widen and rd.get("sigma_label", "unlabelled") == "unlabelled": s = s / 0.6745
    return s


def covariance(rows):
    n = len(rows); C = [[0.0] * n for _ in range(n)]
    for i, a in enumerate(rows):
        for j, b in enumerate(rows):
            v = a["sigma"] ** 2 if i == j else 0.0
            if a["apparatus"] == b["apparatus"]: v += a["scale_sigma"] * b["scale_sigma"] * a["A_claim"] * b["A_claim"]
            if a["medium_key"] == b["medium_key"]: v += a["sigma_n"] * b["sigma_n"] * a["dA_dn"] * b["dA_dn"]
            C[i][j] = v
    return C


def build(readings, widen=False, overrides=None, only=None):
    rows = []
    for rd in readings:
        if only is not None and not only(rd): continue
        c = coefficients(rd, overrides); s = sigma_of(rd, widen)
        row = dict(id=rd["id"], work=rd["work"], cls=rd["class"], apparatus=rd["apparatus"], material=rd.get("material_class", "unclassed"), primary=bool(rd.get("primary")),
                   A_obs=rd.get("A_obs"), sigma=s, scale_sigma=rd.get("scale_sigma", 0.0), A_claim=A_model(c), **c)
        row["scoreable"] = row["A_obs"] is not None and s is not None and s > 0
        rows.append(row)
    return rows


def analyse(rows, L):
    """Per-reading numbers, the verdict and the fits, for one set of rows."""
    out = dict(readings={}, unscoreable=[r["id"] for r in rows if r["primary"] and not r["scoreable"]])
    prim = [r for r in rows if r["primary"] and r["scoreable"]]
    C = covariance(prim) if prim else []
    for k, r in enumerate(rows):
        e = dict(work=r["work"], cls=r["cls"], primary=r["primary"], scoreable=r["scoreable"], n=r["n"], lam_dn_dlam=r["d"], n_g=r["n_g"], n_ext=r["n_ext"],
                 a0=r["a0"], a1=r["a1"], a2=r["a2"], A_claim=r["A_claim"], A_obs=r["A_obs"])
        if r["scoreable"]:
            tot = math.sqrt(r["sigma"] ** 2 + (r["scale_sigma"] * r["A_claim"]) ** 2 + (r["sigma_n"] * r["dA_dn"]) ** 2)
            z = lambda kappa, g: (r["A_obs"] - A_model(r, kappa, g)) / tot
            e.update(sigma_total=tot, kappa_hat=(r["a0"] - r["a2"] - r["A_obs"]) / r["a1"], sigma_kappa=tot / abs(r["a1"]), z=z(1.0, 1.0),
                     z_control_kappa_0=z(0.0, 1.0), z_control_kappa_n2=z(r["n"] ** 2, 1.0), z_no_dispersion=z(1.0, 0.0),
                     z_swap=None if r["swap_g"] is None else z(1.0, r["swap_g"]))
            e["beyond"] = abs(e["z"]) > L
            e["flags_both_controls"] = abs(e["z_control_kappa_0"]) > L and abs(e["z_control_kappa_n2"]) > L
            e["rejects_no_dispersion"] = abs(e["z_no_dispersion"]) > L
        out["readings"][r["id"]] = e
    P = [out["readings"][r["id"]] for r in prim]
    classes = sorted({r["cls"] for r in prim}); sens = sorted({r["cls"] for r in prim if out["readings"][r["id"]]["flags_both_controls"]})
    beyond = [r["id"] for r in prim if out["readings"][r["id"]]["beyond"]]
    if len(prim) < 4 or len(classes) < 2: verdict = "UNRESOLVED-INCOMPLETE: %d scoreable primary readings in %d classes" % (len(prim), len(classes))
    elif beyond: verdict = "FAIL-TRANSFER: %d of %d scoreable primary readings beyond the limit" % (len(beyond), len(prim))
    elif len(sens) < 2: verdict = "UNRESOLVED-INSENSITIVE: readings that flag both controls come from %d classes" % len(sens)
    else: verdict = "PASS: none of %d scoreable primary readings beyond the limit" % len(prim)
    N = len(prim)
    out.update(verdict=verdict, primary_scoreable=N, classes=classes, classes_sensitive_to_both_controls=sens, primary_beyond=beyond,
               family_limit=statistics.NormalDist().inv_cdf(1 - 0.0005 / N) if N else None,
               beyond_family_limit=[r["id"] for r in prim if N and abs(out["readings"][r["id"]]["z"]) > statistics.NormalDist().inv_cdf(1 - 0.0005 / N)],
               rejecting_no_dispersion=[r["id"] for r in prim if out["readings"][r["id"]]["rejects_no_dispersion"]],
               insensitive=[r["id"] for r in prim if not out["readings"][r["id"]]["flags_both_controls"]])
    if N >= 2:
        y = [r["A_obs"] for r in prim]; fits = {}
        b, cov, chi2, dof = gls([[r["a1"]] for r in prim], [r["a0"] - r["a2"] - v for r, v in zip(prim, y)], C)
        s = math.sqrt(cov[0][0]); lo, hi = b[0] - L * s, b[0] + L * s
        fits["one_kappa"] = dict(kappa=b[0], sigma=s, chi2=chi2, dof=dof, supported_interval=[lo, hi],
                                 C_over_c_interval=[hi ** -0.5, lo ** -0.5] if lo > 0 else "not given: the interval for kappa reaches zero or below")
        b, cov, chi2, dof = gls([[r["a2"]] for r in prim], [r["a0"] - r["a1"] - v for r, v in zip(prim, y)], C)
        fits["one_g_at_kappa_1"] = dict(g=b[0], sigma=math.sqrt(cov[0][0]), chi2=chi2, dof=dof)
        if N >= 3:
            try:
                b, cov, chi2, dof = gls([[r["a1"], r["a2"]] for r in prim], [r["a0"] - v for r, v in zip(prim, y)], C)
                fits["kappa_and_g"] = dict(kappa=b[0], g=b[1], sigma_kappa=math.sqrt(cov[0][0]), sigma_g=math.sqrt(cov[1][1]), correlation=cov[0][1] / math.sqrt(cov[0][0] * cov[1][1]), chi2=chi2, dof=dof)
            except ZeroDivisionError: fits["kappa_and_g"] = "singular"
        mats = sorted({r["material"] for r in prim})
        if len(mats) >= 2:
            b, cov, chi2, dof = gls([[r["a1"] if r["material"] == m else 0.0 for m in mats] for r in prim], [r["a0"] - r["a2"] - v for r, v in zip(prim, y)], C)
            one = fits["one_kappa"]["chi2"]
            fits["kappa_per_material_class"] = dict(classes={m: dict(kappa=b[i], sigma=math.sqrt(cov[i][i])) for i, m in enumerate(mats)}, chi2=chi2, dof=dof,
                                                    homogeneity_chi2=one - chi2, homogeneity_dof=len(mats) - 1)
        # a free speed scale for every apparatus: kappa only from contrasts inside an apparatus
        parts = []
        for app in sorted({r["apparatus"] for r in prim}):
            g_ = [r for r in prim if r["apparatus"] == app]
            if len(g_) < 2: continue
            try:
                b, cov, chi2, dof = gls([[r["a0"] - r["a2"], -r["a1"]] for r in g_], [r["A_obs"] for r in g_], [[(r["sigma"] ** 2 if i == j else 0.0) for j in range(len(g_))] for i, r in enumerate(g_)])
                p, q = b; k = q / p; var = cov[1][1] / p ** 2 + q ** 2 * cov[0][0] / p ** 4 - 2 * q * cov[0][1] / p ** 3
                parts.append(dict(apparatus=app, readings=len(g_), kappa=k, sigma=math.sqrt(max(var, 0.0)), speed_scale=p))
            except ZeroDivisionError: parts.append(dict(apparatus=app, readings=len(g_), kappa=None, sigma=None))
        good = [p for p in parts if p.get("sigma")]
        w = sum(1 / p["sigma"] ** 2 for p in good)
        fits["free_speed_scale_per_apparatus"] = dict(by_apparatus=parts, apparatus_without_leverage=sorted({r["apparatus"] for r in prim} - {p["apparatus"] for p in good}),
                                                      kappa=sum(p["kappa"] / p["sigma"] ** 2 for p in good) / w if good else None, sigma=w ** -0.5 if good else None)
        out["fits"] = fits
        models = dict(claim=lambda r: A_model(r), no_dispersion=lambda r: A_model(r, 1.0, 0.0), swapped_frequency=lambda r: A_model(r, 1.0, r["swap_g"] if r["swap_g"] is not None else 1.0),
                      kappa_0=lambda r: A_model(r, 0.0), kappa_n2=lambda r: A_model(r, r["n"] ** 2))
        out["model_scores"] = {}
        for name, f in models.items():
            res = [r["A_obs"] - f(r) for r in prim]
            out["model_scores"][name] = dict(joint_log_density=logpdf(res, C), marginal_sum=sum(-0.5 * res[i] ** 2 / C[i][i] - 0.5 * math.log(2 * math.pi * C[i][i]) for i in range(N)),
                                             beyond=sum(abs(res[i]) / math.sqrt(C[i][i]) > L for i in range(N)))
    return out


def score(design, readings):
    L = design["limit"]; rows = build(readings); res = analyse(rows, L)
    res["limit"] = L; res["registered"] = len(readings); res["primary_registered"] = sum(bool(r.get("primary")) for r in readings)
    brief = lambda a: dict(verdict=a["verdict"], primary_beyond=a["primary_beyond"], one_kappa=a.get("fits", {}).get("one_kappa"))
    S = {}
    S["unlabelled_uncertainties_widened_as_probable_errors"] = brief(analyse(build(readings, widen=True), L))
    S["leave_one_apparatus_out"] = {app: brief(analyse(build(readings, only=lambda rd, app=app: rd["apparatus"] != app), L)) for app in sorted({rd["apparatus"] for rd in readings if rd.get("primary")})}
    S["fused_silica_index_taken_as_already_absolute"] = brief(analyse(build(readings, overrides=dict(medium=dict(fused_silica=dict(relative_to_air=False)))), L))
    S["water_5_C_warmer"] = brief(analyse(build(readings, overrides=dict(water_dt=5.0)), L)); S["water_5_C_colder"] = brief(analyse(build(readings, overrides=dict(water_dt=-5.0)), L))
    S["exterior_taken_as_vacuum"] = brief(analyse(build(readings, overrides=dict(exterior_vacuum=True)), L))
    res["sensitivity"] = S
    res["secondary"] = {k: v for k, v in res["readings"].items() if not v["primary"]}
    return res


if __name__ == "__main__":
    design = json.load(open(sys.argv[1])); readings = json.load(open(sys.argv[2]))["readings"]
    out = score(design, readings); json.dump(out, open(sys.argv[3], "w"), indent=1, sort_keys=True)
    print(out["verdict"]); print("one kappa:", out.get("fits", {}).get("one_kappa"))
