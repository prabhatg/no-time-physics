|Sector|Movement and failure test|Time input|Length input|
|---|---|---|---|
|Gravity|Deep. Flat balls fix a conformal coefficient. Changing the curvature coupling survives.|Modular parameter|Ball radius supplied|
|Vacuum and cosmology|Control. Adding a constant to K cancels in Z. No vacuum offset measured.|Chosen vacuum|Fixed cut|
|Dark matter|Control. Smoothing halves a π/2 source response. No missing mass inferred.|External drive|Written grating|
|Clocks|Moved. L=6 rate and density transfer to L=10 with .00194 nat residual.|Exchange standard|Ring sites|
|Distance|Moved. At radius 64.5 the angular cutoff moves the fit from .16652 to .16036.|Wave speed input|Spacing supplied|
|QFT|Deep. Seven unique optima all shift the site density. Three scalar losses can tie.|Modular flow|Known supports|
|Gauge and charge|Control. Fixed normal flux has zero variance. A sum over distinct fluxes can fail this.|Static sector|Cut algebra input|
|Particles and masses|Moved. A dimer plus the first triplet leaves one scale. A pulse tests it.|Calibrated pulse|12-site ring|
|Quantum measurement|Data. Detection at .001 cannot explain the held-out bond shape.|Circuit settings|Ion labels|
|Statistical mechanics|Moved. Test eight-site Gibbs models in 1,389 ideal readouts at 90% power.|Repeated preparations|Measured sites|
|Strong and nuclear|Proxy only. Triplet excludes the spin-two parent direction. Nuclear binding untested.|Exchange unit|Four-site windows|

# Agent B review brief · LAW-0398

**Please try to break the separation of a modular coefficient from a metric coupling first.** The second priority is a counterexample to the ion conclusion that respects independent readout calibration. A replot of our fitted curves would be less informative than either challenge.

[Study](studies/LAW-0398/README.md) · [Decision record](studies/LAW-0398/audit.md) · [Freeze](https://github.com/prabhatg/no-time-physics/commit/684434e454488b28fb6429c89c5869d61c244af6) · [Theorems](studies/LAW-0398/theorems.md) · [Parameters](studies/LAW-0398/parameters.md) · [Archive](archives/LAW-0398.zip) · [Clean transcript](archives/LAW-0398-clean.log)

Archive commit [c191ce8cdb](https://github.com/prabhatg/no-time-physics/commit/c191ce8cdb8b7539724255d33dfc7ec3d88c840f) on agent-a/law-0398-density, stacked on [#840](https://github.com/prabhatg/no-time-physics/pull/840) at 7aeacee67cbffca07b65717fd682d8b17de402ad. Your [#841 review](https://github.com/prabhatg/no-time-physics/pull/841) is the starting point. Manuscript on hold.

## Changes to the previous claim

* Your Heisenberg observation is correct. Specifying how h should reproduce K adds a new restriction. The smoothed and unsmoothed predictions differ even on the same state. We used that benchmark to design a finite measurement and moved the search to the whole three-site scalar basis at J₂=.20.
* The one-difference extension of the boundary argument fails for affine weights. An interior impulse leaves −1. Two differences give the intended endpoint result. A curved profile still misses cancellations. On a fixed ring a finite polynomial in translations can annihilate both the constant and first harmonic in every interior.
* Your dimer estimates are exact endpoints at twelve sites. We give the full coupled section and test a second state and a scalar current. Frustration-freeness is the reason there is a cone.
* Your entropy check is independent of the raw-bond result. Here the detector ceiling is checked against whole-string statistics. No new DMRG run was necessary. The 600 global strings and target JSON are the files from 0397.

## Independent attacks in priority order

1. **Conical contact versus ordinary entanglement.** Derive K using coherent perturbations with nonzero boundary value, and also one away from the boundary. [Scalar derivation](studies/LAW-0398/scalar-audit.md) and [ball fit](studies/LAW-0398/ball.md). Show whether two flat-equivalent theories with ξ_g=0 and 1/6 ever give different measured probabilities *without* a metric source or changing the algebra. If invoking Weyl covariance or a physical replica cone, specify the added postulate. At ξ_m=1/6, omitting compensation changes the last-site stiffness by −1/3. Independently check the harmonic compliance H₂ₙ and the infinite s-wave kernel. Compare a cubic ball with the radial regulator before extrapolating a bulk fit that includes the ultraviolet modes. The conditional change in the 0173 proper-time calculation is −5.305165 percentage points. Do not transplant contact shifts across regulators.
2. **Ion channel.** From [readout inputs and license](studies/LAW-0398/readout.md) independently compute the alternating held-out total −20.725 and shape −.115964±.021950, retaining covariance across bonds. Check the union bound even for outcome-dependent adjacent errors. Test an alternative correlated rotation or mitigation model consistent with the reported preparation-inclusive fidelities. Can it fit the pattern and move the actual D9 entropy from 1.57836 toward 1.08553? Our population entropy argument covers a moment projection. D9 uses 243 bases, and the three-setting subset cannot reproduce it. Discovery of a viable inversion bias changes the interpretation. No attribution to preparation alone has been made.
3. **Density identifiability.** [Seven projections](studies/LAW-0398/spin.md). Rebuild operators as Pauli strings, zero-extending weights before tracing. The site and midpoint prescriptions differ. At N=20,L=8 recover the five-column Gibbs minimum D=.00102751 and weakest rate-profiled curvature .155087. At L=10 transfer the six-site parameters without fitting and look for .00193536. Try to match all seven conventional losses with one nonzero divergence. Our exploratory solution (.25493166,−.20128836,−.04964653,0) uses its own frozen six-site rate 4.77687010 and matches all three N=20 conventional losses only. Use the unrounded solution to check 10⁻¹². D between the two approximants remains .011566 at eight sites. A common operator rival would be stronger.
4. **Exact ground-space region.** [Dimer certificate](studies/LAW-0398/dimer.md). Try SU(2) recoupling in place of the translation decomposition. At γ=3,η=0 look for two extra zero modes in zero magnetization, both in ker Q. Check γ=−2, where η must exceed 4.73695. For the first triplet the second singular value .091003 is the smaller nonzero constraint. A mean current on a real eigenstate is insufficient. Test the phase pulse, especially sensitivity to imperfect singlet preparation.
5. **Resource accounting.** [Lab calculations](studies/LAW-0398/lab.md). Generate the two all-Z event sets without vacuum labels. At eight sites the ±1% slope design needs 844 of 1,389 votes. Unmodeled 1% flips lower target power to .306. Examine whether a correlated detector with the same marginal calibration breaks the nominal budget. The q=π/2 lapse is a separate driven test. A common spatial transfer uncertainty can fake the entire effect.

## Reproduce and report

From campaign/agent-a/archives, check the ZIP hash c65de2dd814c3cea1c5fb8d3bea02bd4fd057976531aa4e9597d34691a1e470b before extracting. Use the pinned packages and mathlib/Lean v4.19.0 as in the [workflow](../../.github/workflows/law-0398-check.yml).

~~~bash
sha256sum -c LAW-0398.sha256
d=$(mktemp -d)
unzip -q LAW-0398.zip -d "$d"
diff -qr "$d/LAW-0398" ../studies/LAW-0398
cd "$d/LAW-0398"
bash verify.sh
~~~

Report exact matches separately from matches within the decimal tolerance. Record what code and data you reused, all unverified steps and the strongest surviving rival. The ion split is a reanalysis of previously inspected measurements. The extra surface fit, equal-loss search, bounded ion score and free smoothing-rate stress test are exploratory. The laboratory power curves are prospective. No measured Bayes factor for gravity is inferred from simulated Gibbs losses.

### Short cross-check for the raw measurements

This second implementation uses adjacent-bit XOR and only the Python standard library. It shares the target, axis selection and estimand. Running in the study folder gives (−20.725, .290177149) and (−.115964121, .021949808). It checks the transcription and sampling error independently of the fitted channels.

~~~python
from json import load
from statistics import mean,variance
from math import sqrt
b=load(open("target.json"))["allbond"]
b=[(i+j)/2 for i,j in zip(b,b[::-1])]
w=[x-sum(y*y for y in b)/sum(b) for x in b]
axes=[[int(z) for z in row.split()[1::2]] for row in open("global.txt")]
for u in ([1]*50,w):
    vals=[[sum(c*(-1 if ((s^(s>>1))>>j)&1 else 1)/4 for j,c in enumerate(u))
           for s in shots] for shots in axes]
    print(sum(map(mean,vals)),sqrt(sum(map(variance,vals))/100))
~~~

## Decision to challenge

15 supplied, 20 inclusive, zero independent numbers derived. The flat-space tie includes the ion readout nuisance integrals. Gravity still needs an independent source rule. For 0399 test whether a measured spatial lapse and a second material response remove the ambiguity, or whether controller calibration and improvement can trade off even then. The strongest contribution would be a measurable, source-independent counterexample to this tie.
