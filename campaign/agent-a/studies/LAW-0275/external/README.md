# Two distance summaries and a blind direction

[Protocol](plan.md) · [Data and likelihood](constraints.py) · [Checks](check.py) · [Output](check.log)

## Supernovae

Use the Pantheon plus HST Multi-Cycle Treasury compression in [Riess et al., Table 6](https://arxiv.org/pdf/1710.00844#page=8). The six approximately Gaussian coordinates are **inverse expansion rates** H₀/H(z) at z=(.07,.20,.35,.55,.90,1.50). Their reported means are (1.003,.901,.887,.732,.656,.342) and standard deviations (.023,.017,.029,.033,.052,.079). The code transcribes the full correlation matrix including its signs. Exact integer minors check that the rounded matrix is positive definite. For covariance C and displacement d use log likelihood −dᵀC⁻¹d/2 relative to the unrestricted mean. The calibrated supernova standardization, systematics, shape interpolation and spatial flatness enter this compression. No direct H₀ measurement is added. This is an older public measurement used for reproducibility. It does not reproduce the DESI collaboration's combinations with newer supernova compilations.

## Acoustic angle

Use [Planck 2018 VI, Table 2](https://arxiv.org/pdf/1807.06209#page=16), fourth data column (TT,TE,EE+lowE, without the extra lensing likelihood or BAO). Fix z⋆=1089.95 and the ratio r⋆/r_d=144.39/147.05 of the reported central sound horizons. These choices assume reference early physics. Let D=H₀D_M(z⋆)/c and B=c/(H₀r_d). Predict

    100 θ⋆ = 100 (r⋆/r_d)/(D B)

and apply the reported central value 1.04109 and standard deviation .00030 as a Gaussian. This is the angular sound horizon, distinct from the sampled proxy 100 θ_MC. It fixes DB≈94.31566. The function cmb evaluates the angle Gaussian. For integrations, cmb_distance returns B₀=100(r⋆/r_d)/(1.04109 D) and s=B₀(.00030/1.04109). A unit-height Gaussian in B linearizes this constraint. Keep the width factor when integrating under a flat B prior. The isolated Gaussian area agrees within 3×10⁻⁷ over ±12 widths. The change in log likelihood reaches .0361 at five widths and can be substantial in distant tails or where the peak is outside the B prior. Compare exact and approximate scores where those tails matter.

A 0.1% change in the horizon ratio changes log likelihood by −6.02 at the old peak before refitting. Neither that stress nor the nominal angle error marginalizes the underlying joint covariance of r⋆, r_d, z⋆ and θ⋆. An expansion law changing recombination, acoustic propagation, spatial fluctuations, baryon drag or the visibility function needs its own transfer calculation. A fixed acoustic-angle diagnostic can be misleading for precisely those models. A dust-only extrapolation to last scattering is also unsafe. Use radiation for this integral. Treating the supernova, BAO and CMB summaries as independent ignores potential common calibration and large-scale correlations.

## Why the compression can miss a history

Consider a transparent, spatially flat, late reference with 1/E(z)=[.3(1+z)³+.7]⁻¹ᐟ². Add to 1/E the function .1 d[10x³(1−x)³]/dx inside .35<z<.51 with x=(z−.35)/.16, and zero outside. Both endpoint values and the integral of the perturbation vanish. The perturbed inverse rate is positive. Thus the six supernova nodes, radial and transverse distances in the six BAO pairs, and the acoustic-angle distance all agree exactly. At z=.39, 1/E changes by .052734375 and H₀D_M/c changes by .0010546875. The [test](check.py) reproduces both shifts. Real supernovae between the nodes can break this degeneracy. A model with short stochastic fluctuations must be fit through the original distance and redshift likelihoods before making an observational claim. This rival concerns identifiability of the compression alone. No dynamical status is assumed for it.

## Replay

Run bash replay.sh in this directory with the parent requirements. The likelihood function logL(E,DM,B) expects E=H/H₀ with six entries along its last axis, DM=D as defined above and B on broadcast-compatible leading dimensions. sn(E) and cmb(DM,B) can be used separately. All losses are relative to their unit peaks, with constants common to the models omitted.
