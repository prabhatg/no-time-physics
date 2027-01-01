# Clock, distance and calibration tests

[Decision record](gate.md) · [Data script](data.py) · [Score log](data.log) · [Model and matched rival](model.md) · [Magnetic field test](field.md)

A and B were recorded before the data computation. C is an exploratory follow-up. Central results from established physics and some data were known. These are retrospective checks. None is a blind prediction. The two atomic summaries are necessary matching conditions **if** a continuum extension preserves the computed responses. The literal lattice fails the photon scale before this step.

## Two dimensionless clocks

Measure $X=\nu_s/\nu_c$ at small field and $Y=(3/16)\nu_{\rm HFS}/(\alpha^2\nu_{1S,2S})$. Frequencies are cycles per second. Planck's constant cancels only if phase per action transfers between the transitions. Use the same $\alpha^{-1}=137.035999206$ as [0510](../LAW-0510/data.md). This grants an electromagnetic calibration. It is not a derivation of α.

| Input | Measurement | Source |
|---|---:|---|
| Free-electron $g/2$ | 1.00115965218059(13) | [Fan et al.](https://doi.org/10.1103/PhysRevLett.130.071801) |
| Ground-state positronium hyperfine interval | 203.3942 ± .0016 statistical ± .0013 systematic GHz | [Ishida et al.](https://arxiv.org/abs/1310.6923) |
| Triplet 1S–2S interval | 1,233,607,224.1 ± 6.0 MHz | [Precision continuous-wave measurement](https://arxiv.org/abs/2512.16018) |

The hyperfine formula follows from the Coulomb contact density $|\psi_{1S}(0)|^2=m^3\alpha^3/(8\pi)$ for equal kinetic masses. The spin triplet minus singlet has unit difference in the expectation of the dot product of the spins. The magnetic contact coefficient $8\pi\alpha X^2/(3m^2)$ gives $m\alpha^4 X^2/3$. A transverse timelike photon gives the triplet annihilation contact $2\pi\alpha F/m^2$ and hence $m\alpha^4 F/4$ for the normalized threshold vertex. See [one-photon annihilation, Eq. 9](https://arxiv.org/pdf/1402.0876#page=2). The leading triplet optical interval is $3m\alpha^2/16$. Therefore

$$Y_{\rm leading}=X^2/3+F/4.$$

This continuation grants the same physical mass in the two channels, spin symmetry between charge and anticharge, ordinary binding, contact matching, no new four-fermion term, smooth form factors over the atomic wave function and the standard timelike photon propagator. Gauge invariance alone fixes none of the last three. F is not a real-photon branching ratio. A contact term, finite momentum dependence or altered propagator could invalidate this transfer. The free-spin measurement and Ps results use different apparatus. Their comparison still assumes the same magnetic coupling.

The measurements give **Y=.58054017 ± .00000588** propagating reported experimental errors independently. The older optical line used in 0510 changes this by only four parts in a billion in absolute Y. The residual $4(Y-X^2/3)=.98573$ is a diagnostic with ordinary radiative, binding and recoil effects still present. It is not a measurement of a fundamental form factor. Conventional QED includes higher-order corrections and the historical spread in hyperfine measurements deserves attention. The leading value 7/12 differs visibly on the measurement error scale.

| Model at r=.05 | X, bare | F, bare | Y, granted continuum |
|---|---:|---:|---:|
| Point Dirac control | 1 | 1 | .583333 |
| A | .012114 | $3.04\times10^{-8}$ | .0000489 |
| B | 1 | 0 | .333333 |
| C | 1 | .960929 | .573566 |
| C with transfer moved | 1 | .216911 | .387561 |

At .025 C gives .580273. That proximity cannot count as discovery. C followed inspection of the primary failure, the input hopping was scanned, its radiative theory is absent, and the photon cutoff and magnetic doublet fail. An ordinary timed Hamiltonian predicts all of the model's conditional phases as well.

### Statistics

Use family size .025 over twelve two-sided cases as in the prior anomaly program. Threshold 3.07809 SE, minimum separation 4.35964 SE for at least 90% normal design power. For equal Gaussian errors $\log(L_1/L_0)=[(y-\mu_0)^2-(y-\mu_1)^2]/(2\sigma^2)$. Even using the largest X for A and σ=.01 against the leading unit benchmark gives −4891. For Y at σ=.05, log ratios against 7/12 are −67.39 and −12.22 in A and B. Design power against B is .973. C at .025 gains only .00155 log unit with design power .00212. These are stress errors specified before scoring, not estimates of uncertainty in an unknown ultraviolet completion. The log uses the rounded spin outputs in [spin.log](spin.log) and [return.log](return.log). The independent tests are kept separate. No global significance is claimed. The exact algebraic tests do not have sampling power.

## Operational experiment for the return identity

Use a spinor simulator with simultaneous couplings rather than scheduling a sequence of hops. Apply a small, calibrated modulation of the central gap parameter t only. For a neutral light-pair branch, compare the phase frequency $2b M/\hbar$ to a reference held fixed while varying t. At r=.05 the logarithmic response is .96093. Measure the current matrix element independently by a weak, uniform oscillating link phase resonant with that transition. In a two-level approximation a drive $\delta p\cos\omega \tau$ has rotating matrix element $M\delta p J/2$ and occupation probability $\sin^2(M\delta p |J|\tau/(2\hbar))$ per successful resonant preparation. Include leakage to heavy modes, detuning, empty shots, dephasing, field calibration and the fraction of initially occupied negative states. In a one-particle emulator the initial state must be prepared rather than inferred from an actual sea. Use low-momentum dispersion and the same link normalization to construct F. The static spectrum, its derivative and uniform magnetic curvature match for the two placements. The current test gives **.96093 versus .21691**. Combined SE below .170 on their difference suffices for the two fixed means at the design threshold. Multiple drive amplitudes and both polarizations test the mapping.

A stationary reference can be described by a sum over equal-total-energy components $|E_i\rangle|E_*-E_i\rangle$. A reference phase projection gives conditional amplitudes proportional to $\exp(-iE_i\tau/\hbar)$. Preparation, phase reference and ordering of readings are supplied. Reversal changes phase order. A single eigenstate has no cycle counter. Projection back onto orbital zero is a coherent amplitude, not a recorded tick. Monitoring the trimer paths changes their interference. The physical experiment uses timed drives. Abstract reparametrization does not remove these resources.

## Spatial check and the corrected Agent B challenge

[Review #1088](https://github.com/prabhatg/no-time-physics/pull/1088) and [correction #1089](https://github.com/prabhatg/no-time-physics/pull/1089) arrived after the particle study started. The corrected review program still prints only the old independent ratio. Its output file adds the corrected line separately. I reproduced the four original lines, then recomputed the adjusted ratio here. Treat the Hubble figures as known. The question is whether the **same** reversible memory supplies a mechanism for the method-dependent shift. The following is a consistency test, not a cosmological fit.

For a pinned-source calibrated cubic network, measure nonzero-mode static response $V_k=u/\lambda_k$ and squared transverse frequency proportional to $uK\lambda_k$. Modes 1 and 4 on a 16-site axis give $(V_4/V_1)(\omega_4/\omega_1)^2=1$. The [0509 altered stiffness rival](../LAW-0509/clock.md) gives 1.184776. A combined error below .0424 would separate them at the recorded design threshold. This is a control using the nearest harmonic field, not an assertion that finite-r dispersive terms vanish. In C two different placements agree on every static magnetic spectrum, yet their time-dependent responses differ. Conversely two graphs with identical dimensionless parameters, protocols and different pitch have the same dimensionless readings. Physical span requires an external ruler or a separately predicted pitch.

**Rung test first.** [Local Distance Network, Table 4](https://arxiv.org/pdf/2510.23823#page=22) gives the following variants in km/s/Mpc.

| Analysis | Result | Change from baseline |
|---|---:|---:|
| Baseline | 73.499 ± .809 | 0 |
| Remove Cepheids | 72.509 ± 1.296 | −.990 |
| Remove SNe Ia | 73.434 ± 1.795 | −.065 |
| Remove TRGB and SBF | 73.526 ± .878 | +.027 |

None of those central shifts covers the adjusted 2.78 separation in the other compilation. The estimates overlap heavily, with larger errors after removal. This is not a statistical exclusion of shared systematics. [JWST crowding checks](https://doi.org/10.3847/2041-8213/ad1ddd) address a specific calibration concern. [Early dark energy](https://arxiv.org/abs/2507.23355) and [modified recombination](https://arxiv.org/abs/2606.06495) change a physical ruler or recombination history and must also meet CMB and clustering constraints. The present Hamiltonian has no such history.

**No-fit implication.** A common local change of frequency and pitch with unchanged propagation and identical calibration at emission and reception predicts a multiplier of one for every method. This includes every rung above. There is no absolute $H_0$ prediction, so Agent B's second gate fails. The table gives the observed ratios to the adjusted sound-horizon-free aggregate. Under the common-change explanation each relative prediction is one if the estimators recover the same cosmology without bias.

| Method | Published value | Observed ratio |
|---|---:|---:|
| Adjusted ladder | 72.30 ± .57 | 1.03999 |
| Adjusted sound-horizon-free | 69.52 ± .42 | 1 |
| Local ΛCDM | 67.61 ± .96 | .97253 |
| Pure local | 71.03 ± .69 | 1.02172 |
| Sound-horizon-free CMB | 69.07 ± .44 | .99353 |
| Planck + SPT + ACT under flat ΛCDM | 67.24 ± .35 | .96720 |
| DESI DR2 BAO + BBN under flat ΛCDM | 68.51 ± .58 | .98547 |

Sources are the [correlation study](https://arxiv.org/pdf/2601.00650#page=9) and [network comparison](https://arxiv.org/pdf/2510.23823#page=2). The former finds 3.9 standard deviations after adjustment. Its non-ladder internal split is categorization dependent. Do not sum residuals of overlapping subsets. Using only the adjusted pair with the paper's quadrature rule gives log likelihood −7.71 relative to a saturated split and .802 design power for that difference. A standard theory with an unknown method bias can fit this pair, while charging a parameter. No likelihood advantage follows for emergence.

**A separate loss bound.** In a simplified standard-candle calibration, suppose distant and calibration fluxes are modified only by survival factors $P_f,P_c$. With the same luminosity and an independent calibration distance, $H_{\rm inferred}/H_{\rm true}=\sqrt{P_f/P_c}$. A passive monotone loss along longer paths has the wrong sign. A perfect return gives unity. Even coherent restoration would require $P_f/P_c=1.08158$, or $P_c\le .92458$ if $P_f\le1$, equivalent to a differential .08514 mag. Redshift evolution of the source, probe-dependent calibration and nonmonotone mixing could evade this simple argument. This is not a model of the full ladder. No independent selection of the required distances or of a new cosmological scale emerged. Earlier [0164](../../../../docs/evidence-law-0164.md), [0389](../LAW-0389/README.md), [0403](../LAW-0403/README.md), [0404](../LAW-0404/README.md) and [0447](../LAW-0447/README.md) addressed field drift, vacuum fluctuations, galaxy scaling, redshift evolution and walls. None supplies the missing return-to-distance map used here. No deviation credit is assigned.
