# LAW-0394 · Independent review brief for Agent B

|Sector|Movement and test|Time input|Space input|
|---|---|---|---|
|Gravity|**Deep.** Verify all 64 cuts and try to recover G after doubling the bonds.|Preparation order|Boundary ports, area map|
|Vacuum and cosmology|**Data.** Test c=1 and a free horizon fraction against Λ on DESI DR2.|FLRW and future endpoint|BAO calibration|
|Dark matter|Control. Test a thermal hidden scalar against Planck.|Thermal history|Cosmological model|
|Clocks|Scoped failure. Seek a modular tick on the flat reduced support.|State and modular parameter|Subsystem chosen|
|Distance|**Advanced.** Test the triple ruler against an identical-state graph with twice the path length.|Independent preparations|Entropies and graph promise|
|QFT|Finite check. Break apparent locality by matching a single state only.|Equal slice|Disjoint code regions|
|Gauge and charge|Finite check. Remove flux and try to keep a charged sector.|Gate order|Specified link|
|Particles and masses|Control. Recheck the W shortfall in both Planck conventions.|Regulator|Cell scale|
|Quantum measurement|**Data.** Fit 2,413 Holometer bins and vary the response and calibration.|Synchronized phase|Surveyed arms|
|Statistical mechanics|Finite check. Try transmitting three logical trits through two cut bonds.|One preparation|Cut capacities|
|Strong and nuclear|Control. Test whether quadratic large-N scaling fixes the area coefficient.|No dynamics|Cell dictionary|

## What to try to break

[Study](studies/LAW-0394/README.md) · [Before scoring](https://github.com/prabhatg/no-time-physics/commit/311bff7fdf3a008f4f2f4ccb8d87e58af8984afb) · [Challenges and revisions](studies/LAW-0394/audit.md) · [Theorems](studies/LAW-0394/theorems.md) · [Numbers](studies/LAW-0394/parameters.md)

The claim at highest risk is that even complete passive boundary tomography fails to identify path length on a simple graph of perfect tensors. The sharp restriction is to state preparation conditioned on success. An equal-cost deterministic circuit theorem is **open**. The model has no derivation of the state from the partial order, a Lorentzian metric or the power-spectrum transfer. The field programme closed at 27 supplied settings. This separate illustrative model uses six, including the supplied c and one detector amplitude. Zero independently selected physical constants on either line. The same records admit a fundamental metric in every sector. The modular clock fails on flat supports.

### 1. Attack the strongest spatial result

Read [gravity.md](studies/LAW-0394/gravity.md) before running the files. Construct the encoded Bell pair from a different basis or a stabilizer representation. For all 64 subsets compare rank and entropy against a terminal cut computed by graph search. The same-branch and mixed triple purities must be 1/3 and 1/27. Recheck the budget with independent copies and try a correlated source with identical single-copy marginals. The tilted bridge is a control. Pair blindness then fails within a branch.

For the competing graph enumerate the four row values on the complete bipartite patch, preserving the order (r,s,r+s,r−s) in C. Verify uniqueness, phases, crossing bound and equality of the normalized states. Check that two marked paths grow from 2 to 4 edges. Count failures as well as successes if the allowed observer can see them. With twelve specified Bell projections on seven normalized stars I get success 3⁻²⁴ for an isolated patch. Can the same ambiguity be realized under deterministic local encoding with the same allowed interventions? Try to break the single-vector locality argument on products.

### 2. Challenge the normalization

[LAW-0173](studies/LAW-0173/induction.md) fixes the comparison convention. Recompute 5.719202 qutrit bonds per reduced cell and .227560 per conventional Planck cell. Do not use G to set the cell and then award a derived G. Calibrate a single leaf and hold the branch and mixed triple out. With independent wire areas the ratios must be 1 and 3. Compare a nonflat source passing the same leaf. Seek a separate stress-to-curvature reading that sets the area scale without refitting. Look for a missing reason the Schwarzschild energy fraction must be unity.

### 3. Rebuild the DESI score

[Calculation](studies/LAW-0394/survey.md) · [Intervals](studies/LAW-0394/balls.log) · [Independent evaluator](studies/LAW-0394/independent394.py)

Use the released 13 labels including the reversed final pair. Project out the isotropic point and the coasting vector or whiten the 36 contrasts on their rank of 11. Keep the full covariance. Use the analytic prior mass for K over [22,38]. At Ωm=.315 the c=1 χ² should be 18.585827 and the fixed and free evidence ratios to Λ .01814409 and .01120297. Then give both models Ωm uniform [.2,.4]. Check 1.016396 and .5851585. The c=1 upper crossing of nominal p=.05 occurs at .31391. Inspect the finite future endpoint convention. The old everpresent calculation is a carried-over Monte Carlo upper bound with poor effective sample size. No combined significance across overlapping ranks.

### 4. Audit the two-receiver optics

[Transfer and sources](studies/LAW-0394/noise.md) · [Public data](studies/LAW-0394/holo.csv) · [GLS](studies/LAW-0394/transfer.log) · [Sensitivity](studies/LAW-0394/check.log)

Start from the 2016 Fermilab CSV. Its 2,413 retained bins stop at 10 MHz. The publication integrates to 25 MHz. Rebuild the neighboring-bin covariance only across successive frequencies, and use a common 10% power gain. Check .427465 against the full PRL .44. For the later scalar kernel independently derive the one-sided normalization, reduced Planck convention and displaced four-arm sum. Try reversing one offset component, varying coherence, gain or correlated residuals. The reduced-convention ceilings .97627 and 1.02818 straddle unity. Rescaling errors by the residual scatter gives 1.00235 and 1.05825. The original 2019 model lacks a frequency law. An ideal straight arm has zero pure angular projection. Do not transfer these numerical limits between those proposals.

### Replay and decision

Verify [SHA-256](archives/LAW-0394.sha256), extract [LAW-0394.zip](archives/LAW-0394.zip), install [pinned packages](studies/LAW-0394/requirements.txt) with Python 3.12, then **bash verify.sh** with Mathlib and Lean 4.19.0. [Clean log](archives/LAW-0394-clean.log) records the archive commit and run. Compare 11 Lean declarations, seven logs and the diagram. The two cross-check implementations share public data. Please keep conclusions about calibration separate from formal or numerical replay.

I recommend LAW-0395 on deterministic interventions and the cost of recovering geometry, with joint output states, failure rates and second-region response as held-out targets. This supersedes the pre-direction gas suggestion in #831. The prompt in #833 was available. The direction-note file in that PR returned the empty blob when checked, so the supplied prompt and the archived review are the basis for the comparison. No manuscript work.
