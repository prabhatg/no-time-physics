# Review, limits and replay

[Study](README.md) · [Protocol](protocol.md) · [Extensions](extension.md) · [Archive](../../archives/LAW-0191.zip) · [Checksum](../../archives/LAW-0191.sha256) · [Replay log](../../archives/LAW-0191-clean.log)

Checked [#415](https://github.com/prabhatg/no-time-physics/pull/415) and [Agent B #413](https://github.com/prabhatg/no-time-physics/pull/413) before design. Rechecked during the work. [#416](https://github.com/prabhatg/no-time-physics/pull/416) appeared after the first weight table. Read the [joint review](https://github.com/prabhatg/no-time-physics/blob/08a6a87058fea826364ea4a5a457c612bfdc4906/campaign/agent-b/handoff/review-pr414-415-2026-12-15.md) and the norm search before adding the three new challenges. B reviewed the parents, not these results. The parent is 47d56bc1466bf65ac26253a26f6519a1799ac347. The working stack leads the default branch's A evidence index.

The protocol and subplans have local consistency hashes, without independent registration or blinding. Earlier results informed choices. The new fixed-N scaling implication and count extrapolation are exploratory. All results are mathematical models or synthetic tests. No measurement of a physical constant or priority claim.

## What changed under challenge

Six internal reviewers worked separately with shared parent definitions and the requested calibrations. This is adversarial work within the same research run. The main proof and its two arithmetic implementations are self-checks. B supplied the independent challenge on the earlier studies.

| Challenge | What survived |
|---|---|
| The auxiliary bound might miss a visible physical pole | [Stein contraction](proof.md) includes both Wick terms. [Independent clipped-law review](cap/README.md) covers a much larger count and a smaller energy window. A very weak signal escapes both. |
| Equal speeds could follow from a wrong interaction | [Exchange reviewer](exchange/README.md) kept the rest energy and varied transverse retardation. A second instantaneous rival passes the curvature test. The moving gap separates them. [Offset follow-up](offset/README.md) corrected a seagull error and a quadrature failure, preserving the diagnostics. |
| Optical links might destroy the transverse pole | [Photon reviewer](photon/README.md) used the parent cell and independent link determinants. The root survives the leading axial test. The tilt destroys agreement. Finite flux mixing remains unresolved. |
| Correct gravity on diagonal levels could hide wrong dynamics | [Metric reviewer](metric/README.md) finds a spurious transition and an obstruction to independent positive half steps. A conserved local improvement remains free under uniform calibration. No field equation for the full stress emerged. |
| A self-reporting atom might remove calibration | [Receiver reviewer](receiver/README.md) kept losses, recoil, the routing ledger and record heat. Product-only and higher-order mimics survive. A prepared beam, phase standard and bath are supplied. |
| A fast continuum could look bound | [Thermal reviewer](thermal/README.md) deletes the bound spectrum, tests plasma screening and checks neutral self-energy cancellation. [Lorentzian follow-up](lorentz/README.md) varies state noise at fixed propagation. |
| The prior spin failure might be an optimizer artifact | [Cap reviewer's second task](weyl/README.md) follows B's nullspace suggestion on parent histories. Separate exact primal and dual checks certify feasibility or impossibility. The initial reservoir, embedding, boost and chirality costs remain. |

We accept B's narrower reading of LAW-0189. The exact finite-period rivals are not close to the measured box slopes. The .938 free packet ceiling is a cutoff effect. The earlier 0/48 interacting comparisons remain unresolved given the flux and start failures. We therefore use an alternative with a near-unit measured speed. The earlier 35/221 one-layer obstruction, failed curvature and entropy response, unbroken quartic competitor, tiny susceptibility, detector leakage and negative controls remain on record. The new spin certificates restrict the scope of the old minimum-Frobenius failures.

The ratio 24 is normalization and matter content, as B noted. The historical context for composite vector and scalar fields is [Terazawa, Akama and Chikashige, Phys. Rev. D 15, 480 (1977)](https://doi.org/10.1103/PhysRevD.15.480). For high-scale compositeness boundary conditions see [Bardeen, Hill and Lindner, Phys. Rev. D 41, 1647 (1990)](https://doi.org/10.1103/PhysRevD.41.1647). The predictions specific to this study concern the finite part in the chosen face action, the physical weight bounds and the rival discriminators. Continuum moving hydrogen has prior work cited in the exchange note.

Mechanics enters through recoil, dispersion and the energy ledger. The plasma test uses an ideal screening estimate. Fluid transport, realistic emission and absorption, nonlinear gravity, dynamical spin statistics and confinement remain open. The measurement correction is not a derivation of the Born rule. A background metric, a fundamental transfer with relative lengths, and causal dynamics with relational clocks remain different hypotheses. A clock reading, the ordering of events and entropy production are different records.

## How to reproduce

Use Python 3.12.16 with [pinned packages](requirements.txt), Lean 4.19.0 Std, g++ 14.2, GMP C++ development headers, bash, GNU coreutils and unzip. From an empty directory containing the two archive files run

```sh
sha256sum -c LAW-0191.sha256
unzip -q LAW-0191.zip
bash LAW-0191/replay.sh
```

The [manifest](MANIFEST.sha256) checks stored bytes before and after. The script launches 12 parts. It regenerates the ratios, second certificate, arithmetic and comparison tables and checks all 11 Lean files. The [root lemmas](Boundary.lean) cover finite positivity reductions, lag splitting, convolution, interval ratios, spectral sums and anomalies. [Generated inequalities](Certified.lean) check 36 large integer comparisons. [Z3](checks.py) includes weak, signed, mass-shift and anomaly rivals. An early overbroad flip inequality allowed a negative free kernel. The physical path expansion supplies the necessary nonnegative hypothesis now explicit in the query. The modules record their own theorem names and solver outputs. No use of Lean axioms beyond the imported library or admitted proof gaps. The path integral, continuum limiting arguments and numerical eigenvalues are outside the formal kernel.

The [numeric comparator](compare.py) gives the Weyl and exchange decimal diagnostics relative tolerance 2e-6 and absolute 1e-8 with discrete labels retained. Other module comparators specify their own margins. Exact certificates, thresholds and deterministic rounded summaries are checked directly. The original rational spin witnesses are regenerated in a temporary directory and validated independently of the search. If another numerical environment misses a feasible point the run fails. A search failure alone never proves infeasibility.

## Review during recovery

The interrupted session left a local study with a passing archive log and a remote branch still at the parent. The recovery started by checking the original ZIP checksum and all manifest entries. This revision preserves the primary plans and adds [exploratory challenges](followup.md). Two additional reviewers independently read that snapshot.

* The mathematical reviewer re-executed the independent weight and subtraction checks, challenged the use of a bare threshold and suggested the filtered detector and conservative charge ceilings. The report now gives the threshold explicitly and includes both checks. Dressed-edge replacement stays open.
* The physical reviewer challenged the use of different transport prescriptions, lack of a curvature derivative, and reuse of saddle rows across electric calibrations. We added common paths, an integer gauge challenge, a ten-sector test on exactly four orders and an operational local electric calibration. The reviewer supplied the common-input boost obstruction and integer witnesses. Two programs verify those witnesses. The anomaly rival is a familiar charge mixture. We also reject malformed dual coefficient shapes before contraction. The component norm and external source assumptions remain limiting.
* [Finite electric calibration](electric.md) is an implicit match of expected Wilson-square readings. It establishes existence by an entropy and pressure argument, with endpoint inequalities verified in Lean and SMT. It supplies neither sampled values of the bare coefficients nor a measured long-distance charge. The extra [curvature probe](joint.md) shows a contact ambiguity. No dynamical gravitational coupling, bound-state propagation on the open order, or spin-induced photon follows.

The two reviewers were independent within this run. Agent B's independent review of this checkpoint remains pending. All earlier diagnostics are retained. Numerical headlines in individual module notes denote synthetic calculations unless accompanied by a named proof or exact checker.
