# Two physical tests with different meanings

## Published force data

**Decision.** The fixed point $(\alpha,\lambda)=(+1/3,52.300\ \mu\mathrm m)$ is **not excluded by the published attractive contour** under the prescribed interpolation checks. It is not evidence that the force exists.

[Preregistration commit](https://github.com/prabhatg/no-time-physics/commit/15630b495b2c1dbb2393d0d608974b08b78442ad) · [Rule](protocol.md) · [Input rows](force.tsv) · [Reanalysis](force.py) · [Outputs](force.log). This is an open-data reanalysis with previous approximate answers known. [0262](../LAW-0262/README.md) and [0273](../LAW-0273/force.md) already examined this range, including both contours at 52.32466 μm. The independent value here is checking the primary table, exact nominated point, rounding, sign and uncertainty conventions.

Use $V=-Gm_1m_2(1+\alpha e^{-r/\lambda})/r$. A positive coefficient adds attraction. The 52 μm separation of the apparatus and 52.3 μm force range are distinct quantities. The [published paper](https://doi.org/10.1103/PhysRevLett.124.101101) and [open text, Fig. 5](https://arxiv.org/pdf/2002.11761) report 95 sets of three torques, Newtonian $\chi^2=275.0$ for 285 degrees of freedom, and 66 profiled ranges. The figure gives the absolute exclusion curve. The gravitational-strength range bound of 38.6 μm alone cannot decide this question. The paper directs readers to supplemental signed constraints.

[J. G. Lee, UW dissertation, §11.4, Table 11.4, printed p.134 and Appendix A.1](https://digital.lib.washington.edu/bitstreams/6013936a-da00-42b7-ba0a-4dff0cb05bf8/download#page=145) supplies numerical results and processed in-phase torque data with errors, calibration applied and systematic torques subtracted. I found no numerical likelihood at exactly 52.300 μm with full parameter covariance. No reconstruction of unrotated runs was attempted. The input file transcribes the following four rows, converting mm to μm.

|Range μm|Fitted α ± σ|Upper signed|Lower signed|Absolute|χ²|
|---:|---:|---:|---:|---:|---:|
|45|.257 ± .194|.699|−.157|.585|273.13|
|50|.179 ± .142|.494|−.117|.419|273.30|
|56|.124 ± .104|.350|−.0884|.300|273.49|
|63|.0862 ± .078|.251|−.0685|.218|273.71|

The signed limits use the reported $\Delta\chi^2=6.17$ surface. These are not fixed-range one-sided 95% intervals. The displayed absolute integral uses .95 under the fitted Gaussian, while the numbers imply .95449 and .95468 at 50 and 56 μm, closer to two sigma. Preserve both published columns. Recompute exactly .95 as a sensitivity check only.

|Convention|52.3 log–log|52.3 linear|Crossing of 1/3 in μm, log–log / linear|
|---|---:|---:|---:|
|Published positive|.43086|.43880|56.98 / 57.18|
|Published absolute|.36697|.37338|54.03 / 54.32|
|Gaussian absolute at .9500|.36121|.36755|53.74 / 54.05|

Each interpolation band lies above the point. Under monotonicity alone the positive limit is at least .3495 after rounding, still above 1/3. The absolute envelope crosses within this bracket, so monotonicity alone does not decide it. A separate sensitivity test assumes convex log limit versus log range from 45 to 56. Extrapolate the 45–50 secant with lower rounded 50 value and upper rounded 45 value. This gives lower bounds .4252 positive and .3626 absolute. Convexity is additional. No inference at an unlisted range is possible without some regularity. The two fitted rows share data. Their errors cannot be combined as independent measurements. No p-value or exclusion probability is inferred from interpolation.

**Experiment.** For point masses the predicted excess force divided by Newtonian is $(1+r/\lambda)e^{-r/\lambda}/3$, about .24525 at one range. An extended-body torsion test must integrate the Yukawa potential over measured mass patterns, differentiate with angle, and fit the measured harmonics. Scan separations straddling 50–56 μm with longer baselines, reversal, blind torque injections, gap metrology, tilt, thermal and electrostatic controls. Freeze +1/3 and 52.300 before fitting. Publish the signed fixed-point profile including geometry and nuisance covariance. Reaching an attractive upper limit below 1/3 at that range would reject the specified unscreened universal model under that construction. Relative to the interpolated positive contour this needs roughly 23–24% tightening. This does not constrain an unspecified screened or composition-dependent theory, or directly measure a property of the degree-five kernel.

The [2026 short-range review](https://arxiv.org/abs/2605.18212), [HUST measurement](https://doi.org/10.1103/PhysRevLett.124.051301) and [Eöt-Wash overview](https://www.npl.washington.edu/eotwash/inverse-square-law) were checked for context. No stronger point-specific signed likelihood was established here. No pooling or global exclusion claim.

## Smallest independent clock in the two-epoch experiment

For each cell with fixed conformal coordinates let the first color have mean density $r_i a_i^4$. For any positive $l_i$ substitute $(l_i a_i,r_i/l_i^4)$. [Lean](Work.lean) proves equality per cell and for finite sums. On the same cone with Poisson sampling this preserves the full point law and therefore all order statistics. More colors with unrestricted efficiency drift also preserve it. A concrete pair has scale factors (1,2) and rate (1,1), versus flat (1,1) and rate (1,16). Equal coordinate cells have identical expected counts (1,16) under either history.

Put one comoving transition of fixed proper frequency in both epochs. Compare cycle totals over equal conformal exposure windows whose equality has been checked by gaps or an independent pulse transfer. Its unknown common gain cancels. For gains f and g the two models give equal ratios exactly if $(fa)(g l_2 b)=(fb)(g l_1 a)$, hence $l_1=l_2$ for nonzero factors. [Finite cancellation and the drifting counterfeit](Work.log) are formal. For the two cells the ratios are 2 and 1. A free frequency drift $f_i\mapsto f_i/l_i$ reproduces the observations again. With one epoch the overall gain can absorb any rescaling. One invariant clock species at two distinct epochs is minimal under these gain assumptions. It fixes relative expansion for those epochs only.

For continuous power hosts integrate ticks on [1/3,1/2] and [1/2,2/3]. Later-to-earlier ratios are 7/5 in radiation and 37/19 in matter, versus 1 under the flat copying model. As a **synthetic** independent Poisson tick example, condition on the total. Later shares are 7/12, 37/56 and 1/2. With 350 of 600 and 370 of 560 later ticks, exact two-sided binomial p under equal rates is $5.11\times10^{-5}$ and $2.35\times10^{-14}$ respectively. Clock-cycle phase noise in an actual oscillator needs its own measured model.

A feasible instrument control uses interleaved pulse windows, one stable atomic transition, a separately programmable event recorder, and randomized attenuation. Verify equal gate exposure with bidirectional phase transfer. Compare the gated atomic count ratio with the changing recording rate and repeat with a deliberate clock drift. This tests the discrimination mechanism in the laboratory. A cosmological implementation would require a verified comoving standard and transfer law at separated epochs. No atomic clock is presumed available at the singularity. Unmodeled selection, mass drift or window bias invalidates the separation. This resolves the stated restricted ambiguity, leaving a fundamental metric with identical joint statistics entirely possible.
