# A recoil record tested in two sectors

[Decision record](gate.md) · [Evaluator](record.py) · [Output](record.log) · [Future settings](forecast.md)

## What couples to what

Work in units $\hbar=c=1$. A neutral parent releases a unit positive ion and a free electron. Hypothesize a local reference with Coulomb 1s density $\rho(r)=e^{-2r/a}/(\pi a^3)$, $a=1/(\alpha\mu)$ for the electron–ion reduced mass. The interaction at separation applies $U=\exp(i p_z Z)$ to this initially pure reference, controlled by the ion's recoil relative to the parent and projected on the apparatus axis. The two outcomes of projecting onto the initial reference and its orthogonal complement are unmarked and marked. Integrating the characteristic function over the spherical density gives $\phi(p_z)=(1+(a p_z/2)^2)^{-2}$. Thus

$$P(\text{unmarked}\mid p_z)=|\phi|^2=[1+(p_z/p_0)^2]^{-4},\quad p_0=2\alpha\mu.$$

**Extra physical premise.** A positive count requires the mark already at separation. The free electron can be recorded either way. Given kinematics its herald is independent of the mark. No postselection for the positive charge. The model couples a supplied length to impulse and a record, with zero fitted parameters. Unitary overlap alone never requires this extra veto. It distinguishes an unchanged reference from a component orthogonal to it, with inconclusive trials for a kicked state. This is neither an optimal two-state decision nor a prediction of atomic theory.

Use an existing local field/axis, with no dependence on a future setting. A relative coordinate can have equal opposite momentum shifts on pointer and support. A literal additional hydrogenic pair would require work $p_z^2/(2\mu)$ in mean for that kick, potentially exceeding the decay energy at MeV momentum. It cannot silently borrow that work. The most favorable reading uses an ideal degenerate internal memory with this coordinate distribution, an externally prepared coupling and a reset reservoir. Its unitary commutes with a free momentum-diagonal source Hamiltonian and a degenerate memory Hamiltonian in this idealization. Neither localization and switching of that interaction nor its electromagnetic origin follows. A later detector can couple directly to charge and create another record. Charge, momentum and energy must still be transported in the unmarked branch. Ordinary dynamics allows this, which makes the proposed permanent veto particularly vulnerable.

## First calculation, neutron

Use the [campaign benchmarks](https://cerncourier.com/the-beam-bottle-debate-at-psi/) in seconds, magnetic storage $877.8\pm.3$, proton beam $888.1\pm2.0$, and [electron beam](https://arxiv.org/abs/2412.19519) $877.2\pm1.7^{+4.0}_{-3.6}$. Their different sample selections preclude treating the underlying component measurements as additional independent tests. At leading allowed order in the neutron frame integrate

$$p E q^2\,\frac{2\pi\alpha/\beta}{1-e^{-2\pi\alpha/\beta}}\,(1+a_{\beta\nu}\beta u)\,dT\,du/2,\qquad
a_{\beta\nu}=\frac{1-\lambda^2}{1+3\lambda^2}.$$

Here $E=T+m_e$, $p=\sqrt{E^2-m_e^2}$, $\beta=p/E$, $q=782330\,{\rm eV}-T$, and $u$ is the electron–antineutrino direction cosine. Use independent [PERKEO III](https://arxiv.org/abs/1812.04666) $|\lambda|=1.27641(45)(33)$. Neglect recoil-order and radiative corrections and the few ppm standard bound branch. The ideal acceptance is isotropic and independent of energy. Change to $x=\sqrt{T/Q}$ split at $p=q$ and $k=\sqrt{p^2+q^2+2pqu}$, integrating the angular average analytically as $G(k/p_0)/(k/p_0)$ with $G(z)=\int_0^z(1+y^2)^{-4}dy$. Its limiting numerator is $5\pi/32$. Independent direct angular quadrature at seven points checks the recursion. An odd dipole term along the apparatus axis drops out.

| Quantity | Result |
|---|---:|
| Required missing fraction $1-\tau_b/\tau_p$ | 1.15978 ± .22514 % |
| Predicted fraction for $p_0=7453.82$ eV | .535834 % |
| Apparent proton lifetime $\tau_b/(1-F)$ | 882.529 s |
| Apparent electron lifetime | 877.8 s |
| Proton standardized residual, zero loss / frozen law | 5.093 / 2.754 |
| Twelve-comparison p, zero loss / frozen law | .00000423 / .07056 |

These are summary Gaussian diagnostics with $\sigma^2=\sigma_p^2+\sigma_b^2/(1-F)^2$ and relative log likelihood $-z^2/2$ against a saturated mean at fixed variance. The pure proton comparison alone does not reject the frozen law at the chosen family size. The .025 family allocation over six prior candidates and two contrasts uses two-sided critical value 3.07809. The earlier searches and model choices preclude global discovery claims. Resolving the predicted 4.729 s shift from zero with 90% power requires combined SE about 1.085 s. Against a fitted common collection loss this comparison has no discriminating power.

48 to 320 nodes per dimension agree within a microsecond. Varying $\lambda$ by .00056 changes the result by .00012 s and omitting Coulomb by .00059 s. Real response and higher-order uncertainties are separate. Removing $|\cos\theta|<.1$ leaves a loss of .00000726 as a fraction. At 1, 10, 100, 400 and 750 eV proton kinetic energy the ideal losses are 8.45%, 2.67%, .845%, .422% and .308%. This sharp concentration near transverse emission is testable. These are conditional predictions, without a trap acceptance unfolding.

## Independent atomic check

Use [Henkel et al., Fig. 3 and Eq. 2](https://arxiv.org/pdf/1008.1910#page=3). The second apparatus uses thermal rubidium vapor. In 60 seconds at 3.8 kV, $N_i=53762$, $N_{bi}=2235$, $N_e=196547$, $N_{be}=147845$, $N_c=45099$. They subtract backgrounds measured with excitation off. The coincidence window runs from 20 ns before to 80 ns after the peak at $388.81\pm.01$ ns. They estimate accidentals below one part in ten thousand relative to true coincidences. Count **ions per electron herald**, $45099/(196547-147845)=.92602$, reported $.926\pm.010$. Even retaining the whole electron background gives .22946. The denominator excludes events giving neither tag. A common suppression of both tags could be invisible here.

The paper specifies 780 and 473 nm for excitation and ionization and uses the same transition labels in the second device. Treat the wavelength pair as a nominal input. With [Rb threshold 4.177128 eV](https://physics.nist.gov/PhysRefData/Handbook/Tables/rubidiumtable1_a.htm), incident energy $E_L=4.21077$ eV and $K=E_L-I$, the field-free parent-frame upper bound on recoil is $\sqrt{K(2m_e+K)}+E_L=189.64$ eV/c including both photons. This overestimates recoil by neglecting ion energy. A thermal boost largely changes the lab momentum, which the frozen law excludes. Allow 200 eV/c for the nominal test. It gives **at most .002872** conditional visibility even with ideal positive detection, against a conservative lower value .89522. The gap requires only SE below .212 for 90% Gaussian power. At the reported error the quadratic log likelihood penalty versus a free mean exceeds 4200. Do not interpret this extrapolation as a measured tail probability.

The cap assumes a two-photon event, no significant other momentum exchange between defining the parent and ionization, and no electric acceleration yet. It is a condition of the source model, not an independently measured momentum cutoff. Allowing total photon energy up to 5 eV already gives 922 eV/c and visibility at most .0589 for isolated ionization. Allowing 1 keV/c still gives below .070. A contaminating fraction outside the nominal bound would need to exceed 89% of true heralds at the conservative lower value, even with perfect positive detection there. [Stibor et al.](https://arxiv.org/pdf/quant-ph/0702132) provide a separate check with three 778.1066 nm photons, upper momentum 790 eV/c, visibility at most .04364 versus reported .478 ± .026. No pooling of the two apparatus errors.

**Decisive caveat.** The extraction field is present. It can lower the ionization barrier, exchange momentum during separation and then make a very large ion impulse. The nominal 200 eV/c cap cannot apply to a late mark. Starting at rest, only .000260 eV of axial work gives 6491 eV/c, enough for .895 visibility. At .01 eV the model already gives .999999. At kilovolts a late mark is effectively certain. The test rejects the universal pre-extraction veto under its stated isolation assumptions. It cannot time-resolve separation or rule out field-dependent formation. If the apparatus can write the record later, the original neutron prediction also loses its justification.

## Can changing the reference shape save the gap?

Exploratory theorem, discovered after the atomic comparison. Let $f$ be any even log-concave longitudinal coordinate density of the Rb pointer, with variance $S$, peak $M=f(0)$ and characteristic function $\phi$. Use the same shape with widths proportional to inverse reduced mass, arbitrary common scale. For $X,X'$ independent from f,

$$V(p)=1-|\phi(p)|^2=\mathbb E[1-\cos(p(X-X'))]\le p^2 S.$$

Consequently $v\le P^2 S$ if ion coincidences per true herald are at least v with $|p|\le P$. Unknown direction-dependent collection cannot increase the bound given herald independence. For $t\ge0$, $f(x+t)/f(x)$ decreases on the positive support. Integrate over t to see the one-sided survival divided by f decreases, so the hazard is at least $2M$. This gives $\Pr(|X|>x)\le e^{-2Mx}$, hence $2M^2S\le1$. Compact support follows by truncating the survival argument at its endpoint. Parseval gives $\int_0^\infty |\phi|^2 dp=\pi\int f^2 dx\le\pi M$. Applying the angular average to the rescaled proton density yields

$$F\le C M,\quad C=\pi\frac{\mu_p}{\mu_{\rm Rb}}\left\langle\frac1k\right\rangle,\quad
\boxed{2v F^2\le C^2 P^2}.$$

[Lean](Work.lean) checks the algebraic implication and conservative numerical inequalities given those bounds. The Fourier, probability and quadrature steps are analytical and numerical. This uses standard log-concavity and Fourier tools. We make no priority claim. With $\langle 1/k\rangle=1.464492\,10^{-6}$ per eV, the nominal lower v gives $F\le.00068732$ and $\tau_p\le878.404$ s. Even $.22$ at 200 gives $F\le.001387$. With .89 at 300 the bound is .001034. To accommodate the central neutron gap requires $P\ge3374.8$ eV/c at nominal v or a compensating change of assumptions. The 4.85 SE in the log is distance in propagated deficit units, conditional on the bound, with no new significance claim. A normalized angular density bounded by K times isotropic at each k weakens the bound by K for unchanged k distribution.

**Counterexample.** Drop log-concavity while preserving an even unimodal density and a pure state with amplitude $\sqrt f$. Mix two centered Gaussian coordinate densities with proton widths $1/2.5$ and $1/(5\,10^6)$ inverse eV. A weight .108156 on the narrow component fitted to the neutron deficit gives .97515 mean visibility for isotropic Rb recoil of 180 eV/c, leaving room for ordinary collection loss. These are two chosen scales and one fitted weight. This construction demonstrates non-identifiability outside the class. It does not fit the actual angular distribution or derive the scales. A scan of the ion excess energy with independently variable delayed extraction tests the shape. The ordinary absolute response must be calibrated at each setting.
