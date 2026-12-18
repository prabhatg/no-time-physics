# A gauged origin for the order-four selection rule

[Forecast](x-plan.md) · [Integer and interval checks](x.py) · [Results](x.log)

**Decision.** The model can thermalize three light right-handed neutrino partners under a hot thermal history. The same assumptions do not generically predict an observable dilepton resonance or a detectable string background. The two benchmarks separate these tests. Neither the scale v nor the coupling g follows from the discrete anomaly. Assign an incremental cost of 4 if both are fitted. Fix the kinetic mixing to be negligible at the pole, the scalar coupling at the critical value, and the portal small. Releasing any of these adds another parameter. This study gives conditional estimates, without a collider or cosmology fit.

## Charges and the electroweak challenge

Use a compact gauge factor with covariant derivative $D=\partial-i g X A_X$, $X=5(B-L)-4Y$. In the left-handed order $(Q,u^c,d^c,L,e^c,N^c)$ the [exact check](x.py) gives $(1,1,-3,-3,1,5)$ with multiplicities $(6,3,3,2,1,1)$. Thus the SU(5) multiplets carry $10_1+\bar5_{-3}+1_5$, up to the sign convention for the Spin(10) generator. Both mixed nonabelian anomalies, the gravitational and cubic sums, and $X^2Y, XY^2$ vanish per generation. The fermion trace of XY vanishes too, although the light Higgs contributes to kinetic mixing. The charge pattern admits this embedding. It does not supply a grand unified Higgs sector.

Take $\langle S\rangle=v/\sqrt2$ with $X(S)=4$. The S condensate preserves $e^{i\pi X/2}$. The ordinary Higgs doublet H carries −2, so this phase alone flips H. Multiply the generator by the center $-I$ of weak SU(2). The combination leaves both condensates invariant and squares to fermion parity on the stated fields. It acts on weak singlet operators with the same original charge rule. LHNᶜ is allowed, while NᶜNᶜ and $(LH)^2$ carry charge 2 modulo four. No power of S repairs that mismatch. For this unbroken branch the ordinary neutrinoless double beta rate is zero. An observation in LEGEND-1000, nEXO or another experiment would reject the assumed branch.

**Dark matter.** A separate pair of charge ±5 sterile Weyl fermions can have a Dirac mass, but the positive member has the allowed LHNᶜ coupling. Weak decays through mixing need no X violation. We remove the imposed 3 GeV pair from the baseline and all sums here. An independent dark parity would be a new premise.

## The pole and dileptons

For $v\gg246$ GeV, $M_X\simeq4gv$. At leading tree level in the unbroken electroweak approximation, each massless Weyl mode contributes $g^2X_i^2M_X/(24\pi)$ to the width. A complex scalar contributes half as much per charge square. With only three light 16s and one Higgs doublet open, the total coefficient is $3\cdot80+4=244$. The Higgs channels count longitudinal electroweak modes at high energy. The electron plus muon branching fraction is $20/244=5/61$ and the three Nᶜ modes take $75/244$. At $g=.1$ the width is 3.236% of the mass.

| Imposed v | Pole | Width | BPS $G\mu$ |
|---|---:|---:|---:|
| 10 TeV | 4 TeV | 129 GeV | $2.108\times10^{-30}$ |
| $10^7$ GeV | 4 PeV | 129 TeV | $2.108\times10^{-24}$ |

The 4 TeV point faces substantial collider pressure. [ATLAS Run 2 and Run 3](https://arxiv.org/abs/2607.28334) quotes a 5.1 TeV benchmark χ limit. [CMS](https://cms-results.web.cern.ch/cms-results/public-results/preliminary-results/EXO-25-021/index.html) gives mass-dependent dilepton constraints. The gauge normalization, open invisible states and line shape must be matched before importing a mass exclusion. No parton luminosity or detector recast is assumed. The 4 PeV pole is outside LHC production kinematics.

## Thermalization and a failed transfer

**Analytical rate proxy.** Use $\hbar=c=k_B=1$, radiation domination, $M_{\rm Pl}=1.2209\times10^{19}$ GeV, $H=1.66\sqrt{g_*}T^2/M_{\rm Pl}$. With $g_*=112$, a Yukawa rate of order $10^{-24}T$ gives $\Gamma/H\sim4.3\times10^{-9}$ at 160 GeV and decreases toward earlier hotter epochs. The unbroken-phase Yukawa interaction alone is ineffective.

Below the X pole but above electroweak breaking, one right-handed species and its antiparticle can annihilate to a distinct massless chiral pair f with contact coefficient $C_f=5X_f/(16v^2)$ up to sign. For one initial helicity configuration the chiral angular factor $(1\pm\cos\theta)^2$ gives $\sigma=C_f^2 s/(12\pi)$ per color. In the classical massless thermal approximation $n_{\bar N}=T^3/\pi^2$, mean energy $3T$ and $\langle(1-\cos\theta)^2\rangle=4/3$. Thus

$$
\frac{\Gamma}{H}\simeq
\frac{2\cdot25\sum_f X_f^2}{256\pi^3}\,
\frac{M_{\rm Pl}T^3}{1.66\sqrt{g_*}v^4}.
$$

This chemical-equilibrium diagnostic uses the equilibrium target density. Inverse reactions populate an initially depleted state. At $T=M_X/25$ even the single eᶜ channel gives a ratio about 1793 at the high benchmark, assuming the bath reaches this temperature. With all ordinary fermions open the sum is 165 and the high point crosses unity near 2401 GeV. Early decoupling then gives $3(10.75/106.75)^{4/3}=0.14055$ additional effective radiation under instantaneous Standard Model entropy dilution. A low reheat temperature or subsequent dilution can change this. The density 112 in H includes the three partners while equilibrated, whereas 106.75 in the entropy ratio counts only the bath left behind.

The low benchmark fails the extrapolation. At low temperature the Higgs produces a neutral mass mixing. With $g_Z$ the neutral weak coupling, its mass term is proportional to $(g_Z Z/2+2g A_X)^2$. Eliminating Z at low momentum replaces the X current on ordinary fermions by $X-4(T_3-\sin^2\theta_W Q_{\rm em})=5(B-L)-4\cos^2\theta_W Q_{\rm em}$. The three active neutrinos alone contribute 75 to the charge-square sum. At 1 GeV that channel gives a rate ratio about 33 even using the high expansion count 112. Thus the partners likely remain coupled well after electroweak breaking. For illustration, bath entropy counts 86.25 and 61.75 give 0.187 and 0.292 extra species respectively. A precision prediction needs QCD thermodynamics, thresholds, quantum statistics, scattering and a Boltzmann solution. See [Dirac neutrinos and effective radiation](https://arxiv.org/abs/2005.01629) and [recent gauge-mediator constraints](https://arxiv.org/abs/2505.04695). The [parent's early calibration](../LAW-0298/cone.md) would have to be recomputed for a joint fit.

## Local strings

For an independent compact U(1) with unit-charge matter, a unit winding of S carries flux $2\pi/(4g)$. With canonical gauge kinetic term and potential $(4g)^2(|S|^2-v^2/2)^2/2$, completion of the magnetic and scalar gradient squares gives critical tension $\mu=2\pi(v^2/2)=\pi v^2$. The table uses $G=M_{\rm Pl}^{-2}$ and ignores electroweak dressing of the core. A nontrivial global quotient or monopoles in a larger embedding could alter the defects or their survival.

Assume production after inflation and an ideal gravitationally radiating loop with power $P=50 G\mu^2$. Then $P/\mu$ is about $1.05\times10^{-28}$ or $1.05\times10^{-22}$. These are loop power ratios, not a stochastic amplitude. [LISA network forecasts](https://arxiv.org/abs/2405.03740) reach roughly $G\mu=10^{-16}$ to $10^{-17}$ for favorable conventional templates. [Pulsar timing analyses](https://arxiv.org/abs/2404.02705) depend strongly on loop assumptions. Neither benchmark suggests a detectable conventional background. Even reaching $10^{-17}$ at critical tension takes $v\simeq2.18\times10^{10}$ GeV. An actual spectrum requires network production, loop sizes, particle losses, lifetime, redshift history and a reconnection model. If inflation dilutes the strings without restoration there need be no signal.

Integer checks and Arb enclosures certify the arithmetic for the supplied rates and couplings. The rate proxy, entropy transfer and network physics remain conditional. The cosmological time law, mass scale, Newton constant and distances are inputs. A fundamental metric with the same records is allowed.
