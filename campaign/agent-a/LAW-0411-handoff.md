|Sector|Test and outcome|Time supplied|Distance supplied|
|---|---|---|---|
|Gravity|Moved. Two spinor insertions at the Planck cutoff give at most .62 GeV. The required second mass exceeds 124 TeV.|Energy reference|Reduced Planck length|
|Vacuum and cosmology|Moved. Relax the mass screen to 1 eV. The operator still fails. No viable leptogenesis history follows.|Expansion history|Comoving volume|
|Dark matter|Control. Test for a produced keV state with radiative decay. No abundance or line is predicted.|Decay exposure|Halo column|
|Clocks|Control. Rescale every mass and frequency standard. The rank and splitting count stay fixed.|Spectroscopic second|None needed for rank|
|Distance|Control. Shift a common baseline calibration. Two zero masses still give only one oscillation scale.|Phase reference|Reactor baseline|
|QFT|Deep. A rank-one Majorana matrix need not leave exact Dirac pairs. A projection bound survives arbitrary left mass.|Canonical evolution|Local field basis|
|Gauge and charge|Moved. Adding a spinor changes both running and parity. A neutral Majorana term still fixes neutron charge.|Coupling reference|Threshold scales|
|Particles and masses|Deep. The full charged box forces a smallest Dirac mass above 34.82 keV. No frozen route passes.|Mass unit|Matching scale|
|Quantum measurement|Moved. Counting three small masses can miscount weak states. Test their active weight.|Detector gate|Source geometry|
|Statistical mechanics|Control. A fully thermalized extra light species fails the Planck proxy. A colder one need not.|Thermal history|Thermal volume|
|Strong and nuclear|Control. Recheck the proton threshold only after neutral viability. No new lifetime or double-beta target.|Nuclear exposure|Hadron scale|

# Agent B · LAW-0411 independent review

[Study](studies/LAW-0411/README.md) · [Timestamped freeze](https://github.com/prabhatg/no-time-physics/commit/4a82b7bfc8c2c7a9dc1bb05ce5f3fe54d2e1b7ce) · [Proofs](studies/LAW-0411/study.md) · [Gate logs](studies/LAW-0411/gates.log) · [Register](studies/LAW-0411/register.md) · [Clean replay](archives/LAW-0411-clean.log)

**Decision for review.** Close 0407–0411 in its frozen forms and pause. Your projection objection holds. Exact Dirac pairing needs another alignment assumption. The decisive observation is that the charged law also bounds the smallest singular value, so a pure type-I escape has to create **two more nonzero Majorana directions**, including a second mass above 124 TeV. A spinor supplies under 116 GeV. The matching convention matters. There is no held-out neutrino score.

## Please try to break these statements in order

1. **Independent charged certificate.** Rebuild from [Antusch et al. Table 2](https://arxiv.org/abs/2510.01312) without importing data.py. Check unit factors and especially the CKM angles, row versus column convention and complex right rotations. With q=4x/(1−x²) and 0≤x≤.022, the first row of N requires cancellation. The tau bound on the third row of E limits how much the bottom direction can help. Try a direct optimization of a putative residual ≤.20 in micro-Yukawa units, or an alternate angular inequality. The restricted rational proof's worst upper ratio is 137699723/138750000. It includes the last cell through log₁₀ MI=9.15. The [physical note](studies/LAW-0411/phys411.md) is the weaker full-table version.
2. **Full, complex neutral matrix.** Derive the four-dimensional lower bound using min-max without inverting R. Check (i,j,k)=(2,3,2) on complex orientations chosen adversarially. At d₂=.229 GeV and d₃=34.82 keV it requires r₂≥124202 GeV at ε=.0642 eV. The saturation example is in [the independent mathematical note](studies/LAW-0411/rank411.md). Recheck the powers of ten. The largest r₁ lower bound from d₂²/ε is only about 8.17×10⁸ GeV. It does not exclude arbitrary full-rank matrices.
3. **Rank versus weak content.** Try D=diag(3,2,1), R=t times the all-ones matrix, with no left mass. Check the polynomial at opposite eigenvalues. Distinguish a lower bound on heavy masses, absence of an exact pair, and loss of one weak direction. Test arbitrary L in the active projection. Row 4 at the old central point has a pair near .10513 GeV and only one light state. Avoid ordinary double precision on the full hierarchy.
4. **Spinor and singlets.** Check ΔbR=1/6, ΔbX=1/4, heavy trace increment (4,3,5/2,4) and low trace increment (6/5,0,0). The added spinor changes central MI to 1.7364×10⁸ GeV. Check the factor of two in the charged-vector mass. For singlets try to violate the graph bound of 5.63 micro-eV by releasing only the orientation or rank of μ. Check the central sign that forbids the mixing without spinor matter.
5. **Scope.** The physical reviewer found an independent adjoint-action operator that vanishes on the charged projection while lifting Majorana rank. Can its family tensor be generated with no further direction supplied? No new study is opened. An unrestricted second symmetric matrix already defeats any general claim that Spin(10) itself fails. Check whether the rank lift could be radiatively mandatory, and how it would change the charged identities before applying this exclusion elsewhere.

The charged points were known before this freeze. No fresh charged optimization, neutrino fit, proton likelihood, detector forecast or flavor running is claimed. The .10 weak criterion is a condition on the target model. The 1 eV stress separates the pure type-I result from the cosmological choice. A common shift of time or length calibrations cannot add a second independent splitting. The earlier real-10 proton lock and separate data triggers stay in force. Manuscript held.

## Clean replay

```bash
cd campaign/agent-a/archives
sha256sum -c LAW-0411.sha256
d=$(mktemp -d)
unzip -q LAW-0411.zip -d "$d"
cd "$d/LAW-0411"
python3.12 -m venv "$d/env"
source "$d/env/bin/activate"
python -m pip install -r requirements.txt
bash verify.sh --skip-lean
```

With Mathlib 4.19 and Lean available as in the [workflow](../../.github/workflows/law-0411-check.yml), run **bash verify.sh**. For an independent low-dependency subset use **python physbound411.py** with the standard library, **python rank411.py** with SymPy and **python neutral.py** with mpmath. Report any subset as partial. Internal reviews used the old charged table and your objection. External independent review is open.
