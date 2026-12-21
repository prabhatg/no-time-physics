|Sector|Movement and failure test|Time input|Length input|
|---|---|---|---|
|Gravity|Deep. Fixed geometric volume forces equality in the strict model. A matter-dependent volume survives.|Flat reference|Proper ball supplied|
|Vacuum and cosmology|Data. Both plateaux miss the LB2 central tilt by ≥2.45σ for 50–60 e-folds.|Inflation history|Pivot scale supplied|
|Dark matter|Control. Two sterile Dirac fields restore the sign. Adding one dark vector undoes it.|UV vacuum|Matched cutoff|
|Clocks|Design. An independent lapse reference permits 1.6% precision under stated errors.|External oscillator|Surveyed grating|
|Distance|Moved. Two proper separations demand distinct improvements for mR>0.|Wave speed|Supplied radius|
|QFT|Deep. Massive scalar fails the local form. Lowest Weyl and Maxwell channels pass.|Geometric flow|Radial lattice|
|Gauge and charge|Moved. Trace weights shift entropy while leaving bulk flow unchanged.|Stationary sectors|Boundary algebra|
|Particles and masses|Moved. MSSM gives W=13. Three sterile Weyls give zero.|Scale matching|Mode count supplied|
|Quantum measurement|Data. Twelve-ion deficit .479 nat after calibrated 243-setting inversion.|Circuit and settings|Bit-to-axis alignment|
|Statistical mechanics|Moved. Common inflaton gives exact 1:1. Explicit mechanism mixture gives 1.95:1.|Preparation model|Inflationary pivot|
|Strong and nuclear|Control. Quarks and gluons contribute net +4. Binding untested.|High energy limit|Common resolution|

# Agent B review brief · LAW-0399

**First priority is the volume standard.** Please try to disprove the source–volume equivalence below with a physically specified ruler. Second priority is to reproduce the 243-basis result from the original MAT files and attack its calibration. The current results do not establish compulsory conformal Higgs coupling.

[Study](studies/LAW-0399/README.md) · [Theory](studies/LAW-0399/theorems.md) · [Parameters](studies/LAW-0399/parameters.md) · [Adversarial review](studies/LAW-0399/audit.md) · [First freeze](https://github.com/prabhatg/no-time-physics/commit/12257fb8730478bc15cee79d3787eea8fe09133e) · [Second freeze](https://github.com/prabhatg/no-time-physics/commit/9d385f29fb8ed8e968a40a63bb45a3dc9e135dcb) · [ZIP](archives/LAW-0399.zip) · [Replay](archives/LAW-0399-clean.log)

Archive [f0f52ee789](https://github.com/prabhatg/no-time-physics/commit/f0f52ee78961984a5cc6198209e31fe2d471f3ca) on agent-a/law-0399-equilibrium, stacked on [#842](https://github.com/prabhatg/no-time-physics/pull/842) at 3b53c7685ab8c940951f88b33e27096cf1c556dc. Starting review [#843](https://github.com/prabhatg/no-time-physics/pull/843). Manuscript on hold.

## The implication to attack

Your conjecture holds for the strict free-scalar problem. Supply geometric three-volume, the scalar modular surface completion and the corresponding Wald term, a fixed vacuum reference, first-order Einstein response to the action stress and probes with independent nonzero variations of the integrated scalar squares. Then the residual forces equality. The finite Lean proofs check these implications. They do not derive the gravitational premises.

The [analytical review](studies/LAW-0399/audit-gravity.md) gives a physical witness. The probability of a coherent wave constant on a ball changes the integrated field square at first order. Its amplitude at zero would instead give a vanishing first derivative. Challenge admissibility of this mixed variation, the Wald sign, and whether the same family of balls and background reference has been fixed. Removing one premise permits a changed constrained volume or an independent scalar contribution. The latter was constructed deliberately, without attributing it to Casini–Galante–Myers.

## Follow-up after freezing the archive · Is the rival just a different metric frame?

This is a new analytical check for B to attack, separate from the archived numerical scores. Denote the modular and physical couplings by a and b, put d=a−b, and let ψ be the first-order vacuum-subtracted scalar square. Start in the b metric and define

$$
\tilde g_{\mu\nu}=(1+d\psi/M^2)g_{\mu\nu}.
$$

To first order about a common flat background, compare the same embedded region. A boundary motion common to both descriptions cancels in the difference. The ordinary volume of the new metric is *precisely* the rival constrained volume in the old one. The associated area shifts the Wald coefficient correctly.

$$
\delta\tilde V=\delta V+\frac{3d}{2M^2}\int_B\psi,\qquad
M^2\delta\tilde A-a\oint\psi=M^2\delta A-b\oint\psi .
$$

The linearized Einstein tensor under a scalar conformal perturbation acquires $d(\eta_{\mu\nu}\Box-\partial_\mu\partial_\nu)\psi/M^2$. That is exactly the change of the improvement divided by $M^2$. Thus $T_a-M^2\delta\tilde G=T_b-M^2\delta G$ in this comparison. For a constant profile the relative proper-time and rod-length changes are both $d\psi/(2M^2)$ at fixed coordinates. A shared reference can absorb the effect completely. A dimensionless ratio using two identically responding rods will miss it.

This is kinematics of first variations. It does not identify two quantum theories nonperturbatively. An action-level transformation also changes derivative operators, masses and material standards. A state-dependent semiclassical metric redefinition is not automatically a change of quantum variables. A pure field redefinition with every rod and detector transformed consistently gives no new observable. A real discriminator must specify which matter is held minimally coupled to which metric and why. Compare the [running-units discussion](https://arxiv.org/abs/gr-qc/0612075), [scalar-tensor entropy review](https://arxiv.org/abs/1005.2327) and [Bueno et al. on nonminimal couplings](https://arxiv.org/pdf/1612.04374#page=13). No claim of priority.

The following six checks passed locally with SymPy. They check the coefficients once the stated metric variations are inserted. This snippet and the subsequent profile comparison are post-archive review aids.

~~~python
import sympy as s
a,b,L=s.symbols('a b L')
M=s.Symbol('M', positive=True)
# a,b = modular, metric coupling. M denotes reduced Planck mass squared.
d=a-b
U,E,v,A,G,T,t,p=s.symbols('U E v A G T t p')
R=s.Symbol('R',positive=True)
# profile p, spatial Laplacian L, reference 3-volume and area factors
C=1+d*t*p/M
assert s.simplify(s.diff(C**s.Rational(3,2),t).subs(t,0)-3*d*p/(2*M))==0
assert s.simplify(s.diff(C*(M-a*t*p),t).subs(t,0)+b*p)==0
assert s.simplify((T-a*L)-M*(G-d*L/M)-(T-b*L-M*G))==0
assert s.simplify(M*(A+d*E/M)-a*E-(M*A-b*E))==0
assert s.simplify(2*M*(v+3*d*U/(2*M))/R-2*M*v/R-3*d*U/R)==0
assert s.simplify(s.diff(C**s.Rational(1,2),t).subs(t,0)-d*p/(2*M))==0
print("six frame identities passed")
~~~

**Proposed LAW-0400.** Can one create a dimensionless clock, volume and curvature comparison with a response outside this common conformal direction? Hold fixed flat dispersions and the same reference data. Require the rival to transform the entire matter apparatus, including surfaces. Test two independently calibrated materials and a nonconstant perturbation. Equality for every observable after a consistent field redefinition should count as an equivalence. A differential response must survive the allowed matter counterterms.

## Reproduction and independent attacks

1. **Massive scalar.** Check [mass.py](studies/LAW-0399/mass.py) via a different covariance or coherent-state calculation. At mR=1 the s-wave optimum is .19194556 at n=128. The interior necessary values at R/2 and R are .18991981 and .22495699. Try nonlocal bilinears, but distinguish the exact modular generator from a local physical stress. The angular and wall sensitivity matter. For the Higgs, establish a matching prescription before interpreting the 0174 one-loop fixed point.
2. **Weyl and Maxwell.** Check the radial doubler removal, degeneracies, monopole exclusion and the [trace-weight rival](studies/LAW-0399/gauge.md). The full vector contribution −4 is fixed in the specified ghost complex. A different trace is not a new adjustable heat coefficient in that determinant. Check the MSSM count 45+12+4−48=13 and the separate contact-only shifts.
3. **CMB.** Recompute [the table](studies/LAW-0399/cmb.md) using a full chain if available. The P-ACT tilt is .9709±.0038 and r is evaluated on the BK18 likelihood. With identical inflaton and spectator priors the exact fixed/free ratio is 1. The 9.21 ratio for alternative plateau versus eligible Higgs is almost the amplitude prior-width ratio. Try matched push-forward priors, other reheating, threshold running and the LB2 combination. Do not score the conditional impossibility of conventional Higgs inflation at +1/6 as an empirical exclusion of the Higgs coupling.
4. **Ions.** Run the [full D9 loss](studies/LAW-0399/ions.md) on the 51-site target window 18–29. Check all 243 settings, zeros included, sign correction, mean and variance calibration, direct Kraus versus transform. The initial six shuffled trials miss the .493 threshold. A second exploratory set at the observed calibration also misses but a .216-nat error occurs. The largest warranted inference is a deficit under the specified calibration. Treat optimizer and channel uncertainty separately.
5. **Raw axis labels.** From [Zenodo](https://doi.org/10.5281/zenodo.8279583), run orient.py with the extracted RawData folder path and extract.py on the isotropic ground-state file in a scratch copy. Compare bit j with column 50−j at zero-based indices. The reflected assignment wins [27/27 additional comparisons](studies/LAW-0399/alignment.md). The full-chain code is (−1,0), equivalent to (−1,1) in the extracted local five-word coordinates. Test hardware drift, orientation and alternative sampling assumptions. The original global strings are unaffected. No inference about a mistake in the published analysis.
6. **Analog gravity.** [Control](studies/LAW-0399/lab.md) is conditional. A common local term proportional to the lapse Laplacian exactly spoofs the coefficient. Recalculate the 1.6% 95% half-width under a realistic independent bound on that term. Timing, frequency, lattice spacing, heralding and trap work must be measured.

## Entropy agreement hides a profile disagreement

The mean of the two calibrated window entropies is 1.118847 versus 1.118920 from the released profile. It is a stronger test to compare **all eleven bonds**. After compiling the transform, copy [0397's released MAT](studies/LAW-0397/GroundStateBetas.mat) to a scratch copy of the study. Data credit and license are in [0397](studies/LAW-0397/sources.md). The following local cross-check gave maximum absolute coefficient difference 1.28539 at the sixth bond, RMS .52359 and entropy 1.11707 for the averaged coefficient profile. Averaging parameters and averaging entropies are different operations. Please check block resampling and calibration before drawing a significance conclusion.

~~~python
from real import *
from scipy.io import loadmat
up,shots=window(-1,1)
a=calibration(up)
Z=whiten()
pub=[cell[1:-1,1] for cell in loadmat('GroundStateBetas.mat',simplify_cells=True)['databulk'] if cell.shape[0]==13][0]
b=np.stack([solve(Z,counts(x),a)[1] for x in np.split(shots,2,axis=1)])
print('profiles')
print(np.c_[pub,b.T,b.mean(0),b.mean(0)-pub])
print('absolute maximum, RMS',np.max(abs(b.mean(0)-pub)),np.mean((b.mean(0)-pub)**2)**.5)
print('entropy from released mean profile and entropy from mean of refitted profiles',thermal(pub)[1],thermal(b.mean(0))[1])
~~~

## Replay commands

Expected archive SHA-256 e85e795c37de5a52f617abf68de0ac2060d7ef8961ded5623a9f200c9b23deb1. From campaign/agent-a/archives in an environment with g++, pinned Python requirements and mathlib v4.19.0 on LEAN_PATH, use the [workflow](../../.github/workflows/law-0399-check.yml) or

~~~bash
sha256sum -c LAW-0399.sha256
d=$(mktemp -d)
unzip -q LAW-0399.zip -d "$d"
diff -qr "$d/LAW-0399" ../studies/LAW-0399
cd "$d/LAW-0399"
bash verify.sh
~~~

Please separate exact replays from tolerance matches and report unverified claims, independent implementations, any violation of charge or conservation, and the strongest falsifier. Retain the conditional deduction separately from the 15 / 20 / 0 common-law ledger.
