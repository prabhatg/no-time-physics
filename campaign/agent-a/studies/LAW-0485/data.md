# Testing a compulsory reading of the internal clock

This is a retrospective falsification test with [decisions recorded](gate.md) in [a61901d](https://github.com/prabhatg/no-time-physics/commit/a61901d54d07ba04ae3e3e5afd89639fd76c786c) before extracting the numbers. The experiments and their broad purpose were known. The tested statement is that **even with phase-locked external control**, a saturated transfer must suffer an additional, independent covariant timing error on harmonics $0,\ldots,D$. The restriction acts on the nominal ideal operation before ordinary contrast loss. A variant applying only to perfectly isolated devices with exactly zero imperfections has no such empirical test here.

The [model](model.md) maximizes over all clock states and covariant measurements. These are upper ceilings. One-sided error allocation is .025 to the chain and .025 to the atoms, with the atom share split equally over four fits. No spending the unused chain share elsewhere. [Inputs](inputs.csv) and [score](score.log) are small enough to check by hand.

## Six superconducting qubits

In [the experiment, Fig. 2a(iii)](https://arxiv.org/pdf/2405.19408), switching off the closing link of a ring programs a six-qubit mirror path. The five-hop ideal design uses $\tau=640$ ns and $W/h=5/(2\tau)=3.90625$ MHz. These numbers are tied by the pulse program. Its predicted single-excitation arrival at qubit 6 is at most **.821140** with the additional reading and one in the ideal synchronized model.

The green measured bar at $\tau$ is approximately **.69**. The black outline denotes simulation. On the 1191-pixel-wide rendering of PDF page 4, approximate vertical coordinates of zero, unit and bar top were 256, 217 and 229 pixels. Varying edges by two pixels gives .590 to .795. This is sensitivity to reading the plot, **no statistical interval**. The paper uses readout correction by inversion of the assignment matrix. Relaxation and residual couplings, particularly near the middle of the chain, matter. The plotted observable is a corrected population. A parasitic shortcut can even change the exact first moment order. Use five only for the programmed path.

No shot counts, unconditioned launch record or suitable covariance were reconstructed from the figure. See the [published data availability statement](https://doi.org/10.1038/s41467-025-57818-2). Even as a population with independent attenuation, .69 fits either ceiling by a multiplicative efficiency of roughly .84 or .69. A likelihood based only on that mean can attain the same maximum in both models. No significant exclusion, resolved likelihood ratio or achieved power from this plot. An ideal five-step clock needs $M\ge13$ to permit .95 arrival in the independent-error family.

## One atom between two optical tweezers

[Kaufman et al., Supplement, Table S1, first two rows, Eqs. S17–S18](https://arxiv.org/pdf/1312.7182) give two single-atom oscillations per setting in the rubidium double well. For resonant hopping $H=-\hbar J\sigma_x$, $D=1$ and $W=2\hbar J$. The probability of a particular output has form $[1\pm A_i\cos(2Jt-\phi_i)]/2$ in the fit convention. Use **$A_i$** for contrast, not the coefficient $A_i/2$, two-atom interference visibility, or coincidence probability. A constant phase shift is free. An independent covariant error multiplies the oscillatory component by the modulus of its first harmonic, at most .5. Detuning and independent damping can reduce it further. Fit amplitudes refer to the coherent oscillation, not counts at a selected arrival time.

|Panel and launch|$J/(2\pi)$ in Hz|Contrast ± fit error|Simultaneous lower bound|Excess over .5 in fit errors|Power at .56|
|---|---:|---:|---:|---:|---:|
|2B, 1|262 ± 4|.722 ± .015|.6845|14.80|.933|
|2B, 2|same|.765 ± .016|.7250|16.56|.895|
|2C, 1|348 ± 4|.770 ± .020|.7200|13.50|.692|
|2C, 2|same|.830 ± .020|.7800|16.50|.692|

The two nominal half-periods .9542 ± .0146 and .7184 ± .0083 ms use $\pi/(2J)$ from the same fits. They do not independently verify the speed limit. The dimensionless contrast test transfers without fitting a clock parameter between the two settings.

**Statistics.** Use the quoted fit uncertainties as Gaussian standard errors, conditional on the experiment's fit and calibration. For estimate $a$ with error $s$, compute $z=(a-.5)/s$ and the lower endpoint $a-\Phi^{-1}(1-.025/4)s$. Bonferroni needs no independence. The largest nominal one-sided tail is $7.82\times10^{-42}$ before multiplicity. The log profile likelihood of a capped mean relative to an unrestricted mean is $-z^2/2$. With exploratory priors uniform on the true observable contrast over $[0,u]$, the marginal density is $[\Phi((u-a)/s)-\Phi(-a/s)]/u$. Comparing $u=1$ with $.5$ gives nominal log-base-ten ratios 40.81 to 60.89 in favor of the permissive model. These extrapolate many error widths and are fragile to unmodeled systematics. They do not compare entire theories. There is no multiplication of correlated fits or independent replication claim.

**Bias and missing results.** The weakest simultaneous lower endpoint would need a downward correction of .1845 to reach .5. If the tabulated contrasts were conditional on survival, take a constant lost fraction equal to the reported loss plus three quoted errors, .055 or .040. Even giving the missing group a unit sinusoid in antiphase, the unconditional lower contrast is at least $(1-l)A_{\rm low}-l$, with minimum .5919. This stress calculation assumes a common oscillation frequency, sinusoidal subgroups and phase-independent missing fractions. It does not cover arbitrary selection, model-dependent correction of intrinsic clock noise, or preparation and readout errors synchronized with phase. A new trial-level audit is [specified separately](lab.md).

**Verdict.** Reject the universal fresh one-gap comparison under the stated mapping. A larger independent clock would require at least $M=3$ for .7800, or $M=4$ at the .830 point estimate, from $\cos[\pi/(M+2)]$. These minima concern the stipulated clock model only. A shared phase or an entangled conditional history has no such compulsory blurring. The measurements cannot decide whether time is fundamental. Neither experiment tests the proposed three-address contact sequence or measures a spatial metre from energy.
