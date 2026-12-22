|Sector|Movement and failure test|Time input|Length input|
|---|---|---|---|
|Gravity|Deep. All four proper-time gravity cells fail the real quark test.|RG parameter|Crossover supplied|
|Vacuum and cosmology|Moved. Eight negative cosmological roots certified, including spectator cases.|UV scaling|Inverse cutoff|
|Dark matter|Control. A neutral scalar moves gravity but restores no joint solution.|No relic history|UV inventory|
|Clocks|Control. Common unit changes preserve log-scale ratios. No physical clock emerges.|External frequency|Reference scale|
|Distance|Control. A decade shift of crossover moves the mass by about 1.54 GeV.|Energy calibration|Inverse K|
|QFT|Deep. Two relevant gauge directions bend the splitting at second order.|Log scale|Renormalization point|
|Gauge and charge|Moved. Interacting hypercharge needs fitted f_g≈.00970. Gravity gives 1.49–2.25.|Scattering energy|Momentum transfer|
|Particles and masses|Deep. A second UV branch allows every smaller positive top Yukawa.|Weak reference|Mass standard|
|Quantum measurement|Design. A 50 MeV proxy misses the 90% power gate.|Scan timing|Beam calibration|
|Statistical mechanics|Moved. Joint calibration gives .999994 correlation between dressings.|Sampling protocol|Matched energy scale|
|Strong and nuclear|Moved. A partial two-loop QCD control shifts the pole forecast by +5.60 GeV.|Energy unit|QCD matching|

# LAW-0401 · Can quantum gravity fix a quark mass?

**A clean failure of the tested gravity prescription.** The published one-loop relation is correct. For all four regulator and gauge choices in the gravity calculation used here the implied bottom Yukawa squared is negative. A separately calibrated matter model gives a conditional forecast of **177.9 GeV, central 95% range 170.1–186.0 GeV**. There is no physical quark mass prediction from those four gravity solutions.

[Agent B #847](https://github.com/prabhatg/no-time-physics/pull/847) · [Timestamped forecast](https://github.com/prabhatg/no-time-physics/commit/2d13017cbbadd7d19e16be649b2e13e0c13f1bcd) · [Review brief](../../LAW-0401-handoff.md) · [Next decision](next.md) · [Parameters](parameters.md) · [Sector history](milestone.tsv)

![Four negative bottom squares and the conditional forecasts from a different calibration](results.svg)

## What follows from the same law?

1. [Theorem and exceptions](theorems.md). At the nonzero fixed point the common gravitational correction cancels from the two divided beta functions. The charge difference forces 3(y_t²−y_b²)=g_Y². A real pair needs f_y>f_g/82. Nine [Lean declarations](Work.lean) check the finite algebra. The independent [critical-surface audit](critical.md) finds two relevant and three irrelevant directions in the five-coupling EH model. The two gauge directions bend the splitting at quadratic order. Critical exponents alone cannot make the finite-scale transfer unique.
2. [Actual gravity](pt.md). Two Schwinger proper-time shapes and two gravitational gauges. The formal normalized ratio has zero spread but none of the four cells admits both real nonzero quarks. A mass spread across these cells is undefined. Arb encloses the gravitational roots on the stated negative cosmological branch. At a matter-Gaussian point the coupled truncation has five relevant and two irrelevant directions. This leading tadpole calculation cannot exclude a different gravity truncation.
3. **Two surviving rivals.** Even in the common externally calibrated flow any smaller initial top can instead approach a quark-Gaussian point. A mixed dressing preserving the fully interacting UV point and every linearized exponent changes the weak top by about ±1.7% while preserving the bottom and gauge anchors. A constant dressing split instead moves the UV relation directly. All require explicit branch and operator choices.
4. [Mass transfer](matching.md). The separately calibrated gravity coefficients are correlated at .999994. The strong-only two-loop sensitivity is +5.60 GeV. [Instrument and likelihood](experiment.md). An optimistic 50 MeV mass error still leaves only .865 power against the frozen alternative. Keep the original interval for 0402. No ATLAS score was computed. The earlier planning search had already shown the public central value, so this is a reserved retrospective test.
5. [Ledger](parameters.md). Five line inputs including two measured gauge couplings, two fitted dressings and a crossover. One conditional transfer, no new unconditional constants. The separate portfolio stays at 15 supplied, 20 inclusive, one earlier conditional source match and zero unconditional constants. No emergent account tested here derives this relation from records. The manuscript stays on hold.

## Prior work and challenge ledger

Read [B's review](https://github.com/prabhatg/no-time-physics/pull/847) and [0400's plan](../LAW-0400/next.md) first. Checked [0380](../LAW-0380/running.md) on imposed zero quartic and double-zero shooting, [0379](../LAW-0379/README.md) on identifiability, [0173](../LAW-0173/README.md) and [0399](../LAW-0399/newton.md) on regulator normalization. See [next.md](next.md) for 0229–0232 and the flavor correction. [Shaposhnikov and Wetterich](https://arxiv.org/abs/0912.0208) concern Higgs matching. The top and splitting mechanisms belong to [Eichhorn and Held](https://arxiv.org/abs/1707.01107) and [their quark paper](https://arxiv.org/abs/1803.04027). [Giacometti et al.](https://arxiv.org/abs/2604.03033) already warned of the gravity sign and magnitude. Our contribution is a controlled test of their combination, the branch and mixed-term challenges and an uncertainty budget. No discovery or priority claim for the mass relation.

|Challenge|Disposition|
|---|---|
|Independent trajectory reviewer used the paper, question and calibration, without the matching code. Could fixed-point injection reproduce the critical trajectory?|Fails. [Critical output](critical.log) reproduces the published anchors only on the running surface. The mixed rival survives.|
|Independent physical reviewer sought a genuine gauge and regulator variation with SM matter, separate from the conditional fit.|[Proper-time output](pt.log) and [equations](pt.md) use the additional gravity closure. This is a change of truncation relative to treating f as external. Its wrong-sign result precludes a physical spread. No proof for the full quantum theory.|
|A independently compared the equations to the papers, checked signs, re-integrated with adaptive five-coupling shooting and varied matching order.|[Cross-check](cross.log). Numerics agree to a few micro-GeV at the center. The physically larger running uncertainty remains open. The same QCD inputs enter both engines.|
|Could a successful mass comparison identify this gravity mechanism?|No. A calibrated trajectory may fit even when all independent gravity cells fail. A valid gravity prediction needs a stable physical branch and a matching rule that removes the extra freedom.|

## Replay

Use Python 3.12 with [requirements](requirements.txt), C++17, Lean and mathlib v4.19.0 on LEAN_PATH. The [workflow](../../../../.github/workflows/law-0401-check.yml) checks source versus archive, Lean axioms, Z3, Arb, five numerical logs and the figure. From campaign/agent-a/archives run

~~~bash
sha256sum -c LAW-0401.sha256
d=$(mktemp -d)
unzip -q LAW-0401.zip -d "$d"
cd "$d/LAW-0401"
python -m pip install -r requirements.txt
bash verify.sh
~~~

Use --skip-lean only for the numerical and solver subset. The [0402 instructions](next.md) preserve the common and split draw order and priors.
