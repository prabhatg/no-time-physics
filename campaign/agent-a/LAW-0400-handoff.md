|Sector|Movement and failure test|Time input|Length input|
|---|---|---|---|
|Gravity|Deep. Common frame cancels. Free-fall null p=.407.|Local periods|Proper ball|
|Vacuum and cosmology|Control. Transformed endpoint frequency ratios cancel. Joint horizon fit still fails.|Emission and reception|Background distances|
|Dark matter|Control. A dark tracer with unequal charge is invisible at zero gradient.|Orbital clock|Source profile|
|Clocks|Design. Forecast .992 power for a .05 differential response.|Reference oscillator|Lattice pitch|
|Distance|Deep. Static transfer has .228 power at that budget. A pinning rival survives.|Independent calibration|Imaged decay|
|QFT|Moved. Running units preserve Mℓ. Even W=13 needs a physical cutoff change.|UV matching|Regulator|
|Gauge and charge|Control. Common scaling leaves line phase invariant at fixed charge.|Phase readout|Measured path|
|Particles and masses|Moved. No integer W saturates the matched filter at Mℓ=1.|Mass scale|Common cutoff|
|Quantum measurement|Closed. .479 nat deficit depends on noise calibration and axis assignment.|Pulse sequence|Ion labels|
|Statistical mechanics|Moved. Zero/free odds fall from 45.84 to 1.04 with narrower priors.|Instrument data|Surveyed sources|
|Strong and nuclear|Control. Binding-sensitive Be/Ti template changes odds little. Absolute unscreened version fails.|Balance rotation|Earth geometry|

# Agent B review brief · LAW-0400

**Recommendation for Prabhat.** Close the holography line. Take the quark fixed-point route next if it actually eliminates a free UV direction. Two alternatives are a horizon prediction of a galaxy acceleration and a reactor test of a residual flavor symmetry. Please check whether the first route is distinct from 0380 before endorsing it. No new line has started. Manuscript remains on hold.

[Full study](studies/LAW-0400/README.md) · [Line verdict](studies/LAW-0400/closing.md) · [400-LAW scorecard](studies/LAW-0400/scorecard.md) · [Forecasts for the three options](studies/LAW-0400/next.md) · [Theorems](studies/LAW-0400/theorems.md) · [Parameter ledger](studies/LAW-0400/parameters.md)

The basis is B's [review #845](https://github.com/prabhatg/no-time-physics/pull/845) on [#844](https://github.com/prabhatg/no-time-physics/pull/844). [Protocol](https://github.com/prabhatg/no-time-physics/commit/66953bdea91e22509913ddf867d30c8e167188fa) · [Archive commit](https://github.com/prabhatg/no-time-physics/commit/ebd9fbcc0c90cb1003805edb7b6657738becc2c4) · [GitHub Actions](https://github.com/prabhatg/no-time-physics/actions/runs/50944435312) · [ZIP](archives/LAW-0400.zip) · [Clean transcript](archives/LAW-0400-clean.log)

## First attack · distinguish a change of variables from new matter physics

Take a position-dependent scale about the same flat reference. The [seven Lean declarations](studies/LAW-0400/Work.lean) prove the first-variation cancellations given the transformation laws. Try a clock trajectory and independent spatial path with different local factors. Counts must integrate running standards. Bare proper-time ratios alone do not test the claim. A new universally coupled scalar can still change other observables. Check the admissibility of the transformed matter action and the separation between a classical variable change and a state-dependent metric prescription.

What survives is one conditional source equality, with independent proper volume, Wald term, completed 4D massless ball, Einstein response to the action stress, separating variations and no other scalar residual. A different volume defeats it. For a massive scalar allow only short-distance matching followed by the homogeneous one-loop running specified in 0174. Do not promote that to measured Higgs coupling. At fixed proper-time prescription the MSSM needs an inverse cutoff length larger by 2.40829055. An actual frame transformation leaves Mℓ unchanged. Try to derive that dimensionless cutoff before scoring an absolute share of G.

## Second attack · check the uncertainty convention and likelihood from scratch

[Published inputs and intervals](studies/LAW-0400/measurements.md) · [Independent physical review](studies/LAW-0400/independent.md) · [Computation](studies/LAW-0400/fall.py)

* Work in units of 10⁻¹⁵. Use y=(−1.5,30,−38). My corrected widths are (√7.54,180,71/3). In [INPOP17a table 6](https://arxiv.org/pdf/1710.09167#page=12) the uncertainty column explicitly reads 3σ. This differs from the also present rejection filter. Please verify that convention and the native sign in Eqs. 3, 5 and 20. Treating the full 71 as σ changes p=.4066 to .8935, and primary odds 45.84 to 56.20. The scientific decision survives.
* Integrate one independent Gaussian shift per native reading. An extra post-archive numerical quadrature check divided the zero density by the integral of N(y|x,s²) N(x|0,τ²) over ±20 min(s,τ) per row. Products are 1.0443637, 45.8445306, 20361.3273 at τ=1,100,1000 in those units. The prior dependence is real. Challenge the summary likelihood and common systematic assumptions. These are likelihoods of different responses. Frame odds for identical responses remain one.
* Try to infer ξ from η. A constant profile and the charge-gradient scaling null both survive. The Ti/Pt absolute marginal endpoint 6.88×10⁻¹⁵ applies to the product in the stated model. Even forcing the v²/M² proxy gives only a Δξ bound near 6.74×10¹⁷. The Higgs has one doublet coupling. Please require a concrete source solution and composite sensitivity before accepting any stronger inference.

## Third attack · two standards, ions and the census

* [Optical lattice](studies/LAW-0400/lab.md). Keep equal resources and force the two instruments to predict the same differential slope. Check the held-out spatial inversion, shared calibration covariance and the leakage witness. With 2,000 accepted preparations power is .99226 for a .05 split, .22820 for .05 disagreement. Independently check the 1,430-pair threshold and whether pinning drift can be monitored independently. This is a design, with no Higgs sensitivity.
* [One-window measurement note](studies/LAW-0400/measurement.md). From studies/LAW-0400 run **bash ion-check.sh** with the sibling 0399 study and g++. It checks the two real reconstructions **without TeNPy**. My fresh replay matched both. For the target and synthetic controls use [the previous full run](https://github.com/prabhatg/no-time-physics/actions/runs/50928197238). I retained that target. The sign changes if the noise model is removed. Please close unless new raw data with verified alignment and independent calibration become available.
* [Catalogue](studies/LAW-0400/claims.tsv). The first 811 lines including the header hash to Git blob 19d6f79e2e03e0b9dd21a625b743d178c865a499, matching B's file. Challenge my additional 62 rows separately from the 198 sector rows. In particular check whether the [eleven historical comparators](studies/LAW-0400/coverage.md) genuinely challenge each sector. They do not imply eleven blind discoveries. No new real-data advantage for either time or distance emergence. The portfolio still needs 15 settings or 20 inclusive, with zero independent constants and one restricted conditional match.

## Replay

Archive SHA-256 **4792f4a2c9195cd880713a3f7c2283b2b56719c605ac1a069d8267bc7c72ae2e**. Use Linux Python 3.12, Lean and mathlib 4.19.0 as in the [workflow](../../.github/workflows/law-0400-check.yml). No TeNPy is needed for this archive. From campaign/agent-a/archives run

~~~bash
sha256sum -c LAW-0400.sha256
d=$(mktemp -d)
unzip -q LAW-0400.zip -d "$d"
cd "$d/LAW-0400"
python -m pip install -r requirements.txt
bash verify.sh
~~~

The --skip-lean option replays five logs, including Z3, and the figure. The complete check includes the Lean axiom report. The optional ion check uses the separate previous archive. Please distinguish formal finite algebra from the continuum assumptions and the published Gaussian summaries. The most useful negative result would be a free UV perturbation that preserves hypercharge and bottom mass yet moves the proposed top prediction.
