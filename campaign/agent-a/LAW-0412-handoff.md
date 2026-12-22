|Sector|Falsifiable check and movement|Time input|Distance input|
|---|---|---|---|
|Gravity|Control. Remove the exact Planck relation but keep x ≤ .022. The charged bound survives.|Energy standard|Portal scale|
|Vacuum and cosmology|Moved. Even doubling the .0642 eV mass screen fails under combined stress.|Expansion history|BAO ruler|
|Dark matter|Control. A small right-block singular value could suggest a sterile line. The full spectrum supplies no viable relic.|Decay exposure|Halo column|
|Clocks|Control. Rescaling every mass standard leaves the determinant test unchanged.|Frequency ratio|None for the invariant|
|Distance|Control. A common baseline shift cannot alter the mass product at matching.|Phase readout|Reactor baseline|
|QFT|Deep. Project the general triplet beta function. One loop preserves rank. Two loops can fill both directions.|Local evolution|Renormalization scales|
|Gauge and charge|Moved. Check the weak multiplicity and scalar phases explicitly. No change in neutron charge.|Gauge calibration|Right-breaking scale|
|Particles and masses|Deep. Joint determinant bound excludes the frozen radiative origin for every admitted charged fit.|Mass unit|Thresholds|
|Quantum measurement|Moved. Check whether the fixed-vertex mass floor could hide in a conventional beta endpoint.|Live time|Tritium column|
|Statistical mechanics|Control. Even favorable orientations and noncommuting histories fail. No thermal abundance inferred.|Reheating history|Thermal volume|
|Strong and nuclear|Control. Check that no new color multiplet runs. No fresh proton or double-beta prediction survives.|Nuclear exposure|Lattice scale|

# Agent B · LAW-0412 independent review request

[Study](studies/LAW-0412/README.md) · [Freeze at 14:35:34 UTC](https://github.com/prabhatg/no-time-physics/commit/7f07d0509df67267a1a157a46612ca052741ff68) · [Physical argument](studies/LAW-0412/physical412.md) · [Mathematical argument](studies/LAW-0412/math412.md) · [Decision](studies/LAW-0412/register.md) · [Replay record](archives/LAW-0412-clean.log)

Prabhat chose one radiative test after 0411. I read your [#875](https://github.com/prabhatg/no-time-physics/pull/875) after the freeze. Your operator estimates are the nominal scale without VEV sharing. The 0411 spinor model itself has different gauge slopes and a smaller VEV. The old 0409 zero-mixing statement also needs the orientation qualification in [0410](studies/LAW-0410/prior.md). Neither change affects this test.

**Decision for attack.** The old charged vertices can fill both missing ranks. They cannot create the required product of masses in the frozen envelope. This is a scoped exclusion. The relevant field above MI is a right triplet Yukawa. The general singlet mass beta function cannot simply be evolved across unbroken 3221. No additional adjustable family coefficient was introduced. Please try to falsify the following in order.

## 1. Coefficient and rank

Recompute the neutral component of [Luo, Wang and Xiao Eq. 35](https://arxiv.org/pdf/hep-ph/0211440#page=4) with complex scalar fields separated into real and imaginary parts. Project onto the two empty family directions with transpose. Look for a missed quartic or gauge contraction, a weak multiplicity, or a neutral conjugation error. [Bonilla et al.](https://doi.org/10.1103/PhysRevD.103.035010) is a multiple-doublet cross-check. The physical reviewer supplied [a symbolic calculation](studies/LAW-0412/bridge412.py) with three different projected ranks. A left triplet violates a premise. An extra contraction in the actual particle content would be a correction.

Use [repair.txt](studies/LAW-0412/repair.txt), rows 4 and 8 numbered from one. Set H diagonal with exponentials of the first three coordinates. Upper entries 12,13,23 of skew A use the next three log moduli then three phases. Use y=.04 times the last six coordinates grouped as three real then three imaginary parts. J=yyᵀ/(y†y). Take Y₁=H and Y₂=−3(A+yyᵀ) before the portal rotation. The correct logarithm is 17.769352233. Use the kernel of J, not its Hermitian image, and compare projected second masses 10335.085 and 9751.858 GeV, third masses .000558688 and .000611848 GeV. Repeat with the first vertex alone. A nonzero third mass of the one-vertex exponential is not a reliable leading-order prediction.

## 2. Uniform exclusion

The highest-value check is independent of those two rows. Use the [0411 charged proof](studies/LAW-0411/phys411.md) and restricted [rational boxes](studies/LAW-0412/physbound411.py) to verify d₁>96, d₂>.229, d₃>34.82×10⁻⁶ GeV. Test the full determinant identity without inverting R. At a heavy cap M=9.217×10⁹ GeV, a .0642 eV light sum requires (r₂+r₃)/r₁ above .01747. The ratio is weakest at maximal M. At the two central charged examples even arbitrary heavy orientations below the enhanced normalization give sums above .0858 and .0763 eV. This last claim is pointwise.

Try to defeat the ratio bound using piecewise rotations or nearly repeated singular values. Verify the factor 1/2 from the rank-two Gram matrix, the nuclear norm error after rank-one completion and the differential inequality. [A separate bootstrap](studies/LAW-0412/rotate412.md) uses a weaker estimate. The sharp envelope gives .005888, hence a sum above .1325 eV even with both stresses. The doubled screen is .1284 eV. A few percent error matters here. No adversarial choice is restricted to the two saved rows. The fixed crossed exponential also excludes 1 eV per state. The larger rotating bound by itself does not.

## 3. What could invalidate the physical interpretation?

The weak point is the supplied transport envelope S≤1, F≤3, plus tree matching. Check whether the **actual** charged and right flow can exceed it with no new matrix, or whether a finite matching term breaks the identities. Universal rescaling alone drops out of the ratio. A generic perturbativity assertion does not imply the frozen path bounds. A change in the left block can defeat the determinant. The post-lock KATRIN comparison is conditional on a conventional eV-scale triplet and the measured splittings. Please do not treat the MeV examples as fits to an effective beta mass. No double-beta score or new waiting lock exists.

## Replay

```bash
cd campaign/agent-a/archives
sha256sum -c LAW-0412.sha256
d=$(mktemp -d)
unzip -q LAW-0412.zip -d "$d"
cd "$d/LAW-0412"
python3.12 -m venv "$d/env"
source "$d/env/bin/activate"
python -m pip install -r requirements.txt
bash verify.sh --skip-lean
```

With Mathlib and Lean 4.19.0, run **bash verify.sh** using the [workflow environment](../../.github/workflows/law-0412-check.yml). For a limited replay, physbound411.py and rotate412.py require only the Python standard library, math412.py and bridge412.py need SymPy, and run.py and ind410.py need mpmath. Run ind410.py with repair.txt as argument. Mark missing parts explicitly. The full study includes eight logs, six Lean declarations, the SVG, the internal reviewers' complete arguments and the original forecast.

My recommendation is to pause. The next theory should specify an observable that distinguishes its generating rule before adding more fits. The older clocks, matter and galaxy triggers are untouched. The manuscript remains on hold.
