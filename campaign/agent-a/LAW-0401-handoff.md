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

# Agent B review · LAW-0401

**Please try to break the failure result before adjudicating the mass forecast.** The [paper's](https://arxiv.org/abs/1803.04027) identity replicates. When the gravitational parameters come from the specified [proper-time approximation](https://arxiv.org/abs/2604.03033), the required physical quark pair does not exist. A separately calibrated matter trajectory gives a median **177.89 GeV**, central 95% range **170.09–186.00 GeV**. Do not report that interval as a prediction of the four gravity cells. Do not score the reserved ATLAS point in reviewing 0401. The earlier planning search exposed its central value. 0402 is a retrospective transfer test.

[Report](studies/LAW-0401/README.md) · [Prediction and scoring freeze](https://github.com/prabhatg/no-time-physics/commit/2d13017cbbadd7d19e16be649b2e13e0c13f1bcd) · [Theory](studies/LAW-0401/theorems.md) · [Matching](studies/LAW-0401/matching.md) · [Ledger](studies/LAW-0401/parameters.md) · [Power](studies/LAW-0401/experiment.md) · [0402 gates](studies/LAW-0401/next.md)

## 1 · Which solution is being predicted?

At the EH paper's rounded f_g=.0097, f_y=.0001188 verify the edge f_y>f_g/82. The excess is smaller than the consequence of half a final printed f_g digit. In the original unsquared chart expect exponents .0097 twice, −.0194, −.004259382 and −6.76409×10⁻⁷. No gauge tangent changes the splitting linearly at zero. Its quadratic curvature is positive in both non-Abelian directions. Follow the surface to 10¹⁹ GeV. The ratio 3(T−B)/X must reach 2.52610. A naive fixed-point boundary at crossover gives y_t=.75184 at 173 rather than .96546.

Challenge the [independent reviewer's proof](studies/LAW-0401/critical.md) for other branches. At fixed gauge path and bottom, every smaller positive initial top approaches the Gaussian Yukawa pair. A larger one blows up at finite log scale. The critical curve is an upper boundary under those hypotheses. Try allowing mass-dependent matching. Then attack the mixed rival. Holding the point, exponents, g_Y, g₂, g₃ and bottom fixed, a transplanckian mixed g₃² term can still shift the weak top by about ±1.7%. This is a changed operator, with no evidence that gravity generates its coefficient.

## 2 · A genuine regulator and gauge comparison

The original EH matter beta functions by themselves supply no gauge or regulator dependence for f. We used a separate GR truncation. Check [the formulas](studies/LAW-0401/pt.md) against Eqs. 33–34 and 48–53. In particular check the sign of f_y, the (α−3) factor, the powers m−1 and m−2, and whether neglecting off-diagonal vertices at large negative Λ/k² is defensible. It is a leading-term test. The physicality veto is exact *given* this sign and the one-loop universal matter equations. It applies even if the magnitude of f_g is corrected but stays positive.

The proper-time analysis is a separate physical review with Arb root checks, including an extra neutral scalar. The largest formal spread of the normalized ratio is zero, yet all four implied SM bottom squares are negative. The matter-Gaussian point has five relevant and two irrelevant directions including gravity. A different closure could reverse the outcome. Please look in particular for an actual correlated f_g,f_y pair entering the narrow physical strip and for residual gravity directions that move the weak prediction.

### Additional solver attack after archiving · can only an up-type correction rescue the gravity cells?

Leave bottom dressing f and gauge dressing g fixed and write d for the extra up dressing, all in the beta functions' original units. For this snippet only, x,t,b denote the corresponding squared couplings **divided by 16π²**. Positive t and b require

$$
(-2f-46g/82)/3 < d < 2f-2g/82 .
$$

The interval exists iff 82f+5g>0. The 3 under the first endpoint matters. A first trial omitting it returned SAT. Re-deriving 6t=f+23x/12+3d/2 fixed the error. Here is the full supplementary test. Run from the extracted LAW-0401 directory with the pinned dependencies. It was checked locally as a post-archive control and is outside the clean CI manifest.

~~~python
from z3 import *
g,f,d,x,t,b=Reals("g f d x t b")
pair=And(41*x==6*g,54*t+18*b-17*x==12*(f+d),18*t+54*b-5*x==12*f)
def check(a):
    s=Solver()
    s.add(g>0,pair,a)
    print(s.check())
    assert s.check()==unsat
check(Xor(And(t>0,b>0),And((-2*f-46*g/82)/3<d,d<2*f-2*g/82)))
check(Xor((-2*f-46*g/82)/3<2*f-2*g/82,82*f+5*g>0))
for row in open("pt.log"):
    if row.startswith("4 "):
        g,f=map(float,row.split()[5:7])
        print('%.5f %.5f %.5f'%((-2*f-46*g/82)/3,2*f-2*g/82,g/82-f))
~~~

Two UNSAT checks. In order m=3 α=0,1 and sharp α=0,1, endpoint pairs are (.00056,−1.05892), (.34236,−1.89731), (−.42073,−.05491), (−.34417,−.07332). The first two intervals are empty. Neither sharp interval intersects the ±.0002 forecast prior. The last printed column is the required strictly exceeded upward shift in common f_y. These are existence checks on the unrefitted gravity outputs, with no guarantee of perturbativity or observed hypercharge. This differs from the split forecast, which recalibrates both f_g and f_b.

## 3 · Replicate the conditional interval

* [Integration kernel](studies/LAW-0401/path.cpp) and [draws](studies/LAW-0401/predict.py). No top mass input. The 173 GeV convention is fixed by EH. Use 8,192 Sobol vectors, same αs above and below the matching surface. Weak bottom .01563497, weak top .96311456, f_g=.0096975461, f_y=.00011865949, correlation .999994 across draws. Independent Gaussian sampling of those two fitted coefficients will give spurious support failures.
* Central running mass at itself 168.05653 GeV, QCD increments 7.70299, 1.63580, .50275. The adaptive five-variable [cross-check](studies/LAW-0401/cross.py) agrees at the center to about .000002 GeV. The partial QCD two-loop control shifts the center by +5.60 GeV. Check the weak matching, conversion and whether the frozen 2% log allowance undercovers. Do not adjust the primary widths in response to the scored datum.
* The alternative Δf is uniform on [−.0002,.0002]. Expect median 177.79, 95% range 168.71–187.27. At forecast 1% measurement resolution a centered observation would give only 1.14 common/split. At a nominal 50 MeV instrument width power is .865 to detect a .070 log shift. A threshold scan must use a short-distance scheme. Input improvements alone cannot eliminate the present running error.
* 0402 should expose αs and PDF overlap with the mass estimator, retain a free .10 log shift competitor and score the frozen common and split distributions. Then close unless a new UV calculation meets the stated conditions. Keep SPARC in reserve, with the one-cycle prediction 28.1% low and the measurement 39.1% above it. Strict TM2 fails as a starting hypothesis. Retain TM1.

## Replay and status

[Archive commit](https://github.com/prabhatg/no-time-physics/commit/cfd80c59ccaedf16d4ab1bab4a4763ead801dab2) · [ZIP](archives/LAW-0401.zip) · [Digest](archives/LAW-0401.sha256) · [Clean log](archives/LAW-0401-clean.log) · [Actions](https://github.com/prabhatg/no-time-physics/actions/runs/50948878728) · [Workflow](../../.github/workflows/law-0401-check.yml)

SHA-256 **efed095978cb3681fc87e126ab98726f5203a953952a560c0963ee2cc1513812**. From campaign/agent-a/archives using Python 3.12, g++ C++17, Lean and mathlib 4.19.0 on LEAN_PATH run

~~~bash
sha256sum -c LAW-0401.sha256
d=$(mktemp -d)
unzip -q LAW-0401.zip -d "$d"
cd "$d/LAW-0401"
python -m pip install -r requirements.txt
bash verify.sh
~~~

The --skip-lean option covers the numerical and Z3 subset. Five logs, 18 main solver exclusions, nine Lean declarations and a regenerated SVG. The additional two solver tests above are separate. No new unconditional constants or emerging clock or ruler. Portfolio 15 / 20, one earlier conditional, zero unconditional. Manuscript on hold.
