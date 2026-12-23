# Two laboratory tests, both prospective

## 1. Lowest-cost test of the clock claim

Use a logic board with an independent hardware counter, coded source IDs and a 32-stage broadcast pipeline. Record immediate and delayed paths at every hop with the same local counters. Inject a common launch token to both species. Use four equiprobable routes at each stage, one spending a tick inside the delayed cell. A second operator selects transparent or delayed service while hiding path choice. Vary physical time per tick, reverse the route, shift the launch spacing and test overlapping IDs separately. Distinguish completed local actions from timestamps assigned by the readout. Check a looped-back known delay and a hardwired transparent channel.

With one tag per preparation the observable is whether it arrives later than 32 completed steps. Both reachability and total eventual transmission agree in ideal runs. The ideal late probability is zero versus $1-(3/4)^{32}=0.99989955$. For a prospective blinded test of **one unknown channel**, require three independent launches and two late votes. If the conditional error per launch is at most .02 for both hypotheses, the majority error is at most $3(.02)^2-2(.02)^3=0.001184$. Treat a missing, corrupted or revoked record as an error in validation. Require externally demonstrated joint completeness at least .995 and count an incomplete campaign as undecided, giving prospective power at least .9938 and false positive probability below .01. No replacements. Shared firmware faults can destroy independence. Pilot error and counter capture on separate equipment. Estimate $30–150 incremental parts, one or two engineering days with a board and logic analyzer available. This falsifies the sufficiency of shortest paths in the apparatus. The transparent and delayed timing laws are selected by design.

## 2. A harder test with calibration hidden from the prediction

![Two impulse responses after calibration](trace.svg)

[All 81 readings](trace.csv) · [Simulation](flux.py) · [Moments and error budget](flux.log) · [Lock](gate.md)

On a side-three internal cube invert sign when crossing a boundary in each direction. Allowed axial phases are π/3, π and 5π/3. The symbols λ=0.5, 1, 1.5, 2 have multiplicities 8, 12, 6, 1. If their fractions are $p_j$, a five-coordinate visible realization has diagonal $1,\lambda_1,\ldots,\lambda_4$ and couplings $-\sqrt{p_j\lambda_j}$ between the root and each branch. Use $\ddot Q=-KQ$ in dimensionless time. A direct implementation uses 82 coordinates including the root and three fluxes at each site. The two computational representations agree within $10^{-10}$ on every frozen sample. The direct implementation formed the incidence and curl matrices. Both used the same numerical eigensolver. The five-coordinate realization is an exact observational rival for this port.

Start with zero displacement, unit visible velocity, all other velocities zero. The predicted signal is $v(t)=\sum w_j\cos(\sqrt{E_j}t)$, where E is a squared frequency and w the squared visible eigenvector component. The zero line is constant velocity, so the corresponding displacement grows. Allow headroom over the full 20 units, including the launch, or measure the velocity directly. A decoupled port stays at one.

To build the cheaper rival match the zero weight 0.453781513 and the first four positive-spectrum moments $M_i=\sum_{E_j>0} w_j E_j^i$, i=0 through 3. Solve for the monic quadratic orthogonal to 1 and E under this measure. Its roots are 0.841041 and 2.143807, weights 0.131249 and 0.414969. Thus the measured early-time expansion agrees through order six. The fourth moment must differ because the squared quadratic integrates to zero only for the rival. Calibration uses early derivatives or independent component measurements with the zero component measured separately. No data at or near t=10 may tune the calibration.

|Normalized visible velocity|Flux|Two-mass rival|
|---|---:|---:|
|t=0|1|1|
|t=10|0.30800008|0.12612934|

Implement with coupled integrator pairs or a sampled linear system using external converters, reference oscillator and independent drive monitor. Set one time unit to 1 ms. Record every 0.25 ms and oversample internally. Reverse the launch sign, sum energy across modes and check the zero channel. For a component build measure damping, sampling and gain separately. The bound $|v'|\le\sqrt{\sum w_j E_j}=1$ gives a timing error contribution below .002 for jitter below 2 μs. Allow at most .008 additional bias for calibration, finite pulse width and damping combined, verified on held-out pilot standards. Reject hardware outside tolerance. Supply power, integrator reset and cooling externally.

A blind operator loads one of the networks. Average 24 independently reset impulse responses of the same hidden network at 10 ms. Classify above 0.21706471 as flux. Given independent Gaussian errors with SD ≤.08, absolute bias ≤.01 and a complete campaign, each worst tail is $3.60\times10^{-7}$ or less. The conditional Fisher information for the mean is at least 3750. Count all 24 scheduled records, including clipping, missing triggers and invalid zeros. At .998 campaign completeness the lower power bound is .9979996 with no decision for an incomplete campaign. Without the noise, bias and completion assumptions these guarantees do not hold. Estimate $100–500 incremental parts and two to five engineering days if converters and a scope are available. The estimate is for a reduced network, not 82 analog channels.

## 3. Direct physical challenge

Existing timing and precession data are cheaper than new hardware for large speed differences. Compare the phase of a calibrated wave and the static force under an independently variable physical range if a much larger scale is ever justified. A detected extra attraction with a different sign of the linked phase would disfavor the [constant low-mass density prediction](flux.md) under those assumptions. At the frozen grain there is no credible terrestrial signal or quoted detection budget. Neither electronic test establishes a quantum graviton, emergent spacetime or a violation of relativity.
