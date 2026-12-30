# Measurements and competing explanations

The [decision](gate.md) was [saved before scoring](https://github.com/prabhatg/no-time-physics/commit/5ff2a3d17c9dc03fc1b89b7263725d81f099905d). These are retrospective tests with prior knowledge, especially of cesium. The four nominal .0125 comparisons cover one cesium family, lithium, S and Si. They address different conditional hypotheses. No joint discovery probability. Other calculations, including the sodium transfer, joint phases and differential nuclear sign, are exploratory. [Scores](score.log) · [Code](score.py).

## Source information and 44 cesium readings

In an ordinary closed kick loop, the amplitude depends on an interaction and a dispersion. If the only variable is instead a source prepared in state $\rho_z$, two fixed conditional unitaries give $C(z)={\rm Tr}(\rho_z U_0^\dagger U_1)$. Include all initial information accessible to them. Spectral measurement of the relative unitary turns this into an average of unit phasors. The centered phase covariance with the score of that measurement gives

$$
|C'|^2\le F_Q(1-|C|^2),\qquad
V^2(\partial_z\arg C)^2\le F_Q(1-V^2).
$$

The complementary optimal path trace distance is $\sqrt{1-V^2}$ on a full purification and at most this on a subsystem. High visibility alone does not tell us whether the source returned to its initial state. For symmetric setting responses $X\pm iY$ and input root fidelity f, $X^2+Y^2/(1-f^2)\le1$ when $f<1$. Orthogonal preparations can label any phase. Identical preparations give identical responses. See [independent derivation](program-audit.md) for the sharp unequal-visibility bound and optimal probabilistic loophole.

Use n copies per arm of $|\psi(r)\rangle=\sqrt{1-r}|0\rangle+\sqrt r|1\rangle$ with opposite variations $r\pm z$. No other z input, entangled processing allowed downstream. Pure-state differentiation gives $F_Q=2n/[r(1-r)]$. Require the phase slope $2n\theta$ of the inherited terrestrial load law at equal load. Use the local approximation for the small arm height difference. Across 83 μm on the supplied Earth radius the relative load variation is below $1.4\times10^{-11}$, negligible in the ceiling if the slope rule holds locally. Define

$$
r=-\operatorname{expm1}(-gR/c^2),\quad \theta=mc^2\delta_P/\hbar,\quad
n=\lfloor t/\delta_P\rfloor,\quad A=n\theta^2r(1-r).
$$

With $m=2.207\times10^{-25}$ kg, $g=9.8$ m/s², $R=6.37\times10^6$ m, $\delta_P=5.391247\times10^{-44}$ s, $A/t=1.32479441$ per second. This is a test of LAW-0495's proposed stream, separate from the atomic step tested below. A joint controller has $V\le1/\sqrt{1+2A}$. Independent arm controllers each tracking slope $n\theta$ with factorized overlaps give $V\le1/(1+A)$.

**Why the older tighter classical bound cannot be applied.** At the operating point let ψ denote the full coherent input and η its normalized orthogonal tangent in a parallel phase convention. Assign eigenvalues $e^{\pm i\alpha}$ to $(\psi\pm\eta)/\sqrt2$. The expectation is $\cos\alpha$, its derivative $i\sqrt{F_Q}\sin\alpha$. Choosing $\tan\alpha=2n\theta/\sqrt{F_Q}$ saturates the joint bound locally. This needs the operating point, a collective processing basis and coherent access to every input. The centered absolute-score factor .798 for already measured independent bits in LAW-0495 is unavailable here. One fixed expectation is still simulable by a spectral draw. Correlated inputs, stored training data, preprogrammed Hamiltonians and losses are different models.

[Victoria Xu et al., Fig. 2B](https://arxiv.org/pdf/1907.03054#page=2) · [Zenodo](https://zenodo.org/records/3451459) · [unchanged file](Xu2b.csv) from LAW-0495, Fig2b_rawData.csv, MD5 f9dbc976f5f69f6d0e5870f1463a9e20, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Columns are pulse spacing and hold in ms, fitted contrast and its reported error. The apparatus has a nominal half-contrast limit from port geometry. We retain the frozen, permissive unit ceiling, assuming measured contrast does not exceed the underlying modulus. A stronger multiplicative half-factor needs a model of port weighting. Atom survival and fitted detection asymmetry need not sample all launches. The data do **not** directly measure the derivative with respect to z.

| Readout | Above threshold | Largest deviation | Most information required relative to input |
|---|---:|---:|---:|
| Independent arms | 9/44 | 18.59 errors at 3.0107 s | 2.3914 |
| Joint coherent | 1/44 | 3.8204 errors at 4.0607 s | 1.02881 |

One-sided normal threshold 3.44637 from .0125/44. At the joint peak (.516 ms) contrast .33052478 ± .01018447 exceeds .29161602. The union-bound p is .00293 with valid marginal errors, even with inter-row correlation. At this row alone the best constrained Gaussian log likelihood trails a free attenuated ordinary fringe by 7.30. Row selection prevents reading this as an evidence ratio. The ordinary envelope permits all rows with independent attenuation. The excess is fragile. A 1.41% slope reduction or 2.88% extra quantum information removes this simultaneous rejection. A true excess .04 gives .685 marginal power at the peak uncertainty, rising to .90 at .00846. Survival bias or a misestimated systematic can also change the decision. These numbers constrain a calibrated information budget, not all quantum models of gravity.

## Can one step explain a clock, recoil and rest energy?

Start with a directional two-state amplitude. Each event mixes directions by $e^{-i\mu\sigma_x}$, then streams by one link in opposite directions, $e^{-ik\sigma_z}$ in Fourier space. The determinant is one. Half the trace gives $\cos\omega=\cos\mu\cos k$. Use a selected positive branch $0<\mu<\pi/2$, small k, $E=\hbar\omega/\delta$, $p=\hbar k/(c\delta)$. Spatial pitch, orientation, event sequence, phase scale and c are inputs. This is a free one-dimensional quantum walk. No microscopic selection of μ. Local impulses in a single band require preserving the band or measuring and controlling leakage, spin rotations and geometric phase.

Differentiating the dispersion gives the group speed β in units of c, relative gap rate H for an infinitesimal internal rest-phase change at fixed momentum, and low-speed inertial mass $m_I$.

$$
\beta=\frac{\cos\mu\sin k}{\sin\omega},\quad H=\frac{\sin\mu\cos k}{\sin\omega},\quad
H^2+\frac{\beta^2}{\cos^2\mu}=1,\qquad
m_Ic^2=\hbar\tan\mu/\delta .
$$

Since $1-\beta^2=\sin^2\mu/\sin^2\omega$, the longitudinal recoil curvature obeys an exact transfer
$E''(p)/E''(0)=H(1-\beta^2)$. Thus normalized to their respective special relativistic predictions, gap rate and moving recoil curvature have **the same** fractional anomaly. Special relativity satisfies the equality with zero anomaly. A clock-only perturbation can break it. Measuring both at matched speed and independently measured momentum is more informative than either reading alone. The low-k expansion is
$\omega=\mu+\cot(\mu)k^2/2-(\cot(\mu)/24+\cot^3(\mu)/8)k^4+O(k^6)$.
Consequently the [four-loop ratio](experiment.md) differs from the relativistic value by $-k^2/3+O(k^4)$ at fixed μ and small $k\ll\tan\mu$. [Numerical derivatives](dispersion.log) check 20 cases and compare exact finite recoils.

Write $\lambda=m_uc^2\delta/\hbar$ and $x=m_I/m_u$. The rest energy in atomic units is $F(x)=\arctan(\lambda x)/\lambda$. Fix λ=1, giving $\delta=7.0662\times10^{-25}$ s. The connected limit λ→0 recovers ordinary free dispersion at fixed physical mass and momentum. If masses instead add in the internal rotation, **inertial** masses compose by $(x+y)/(1-\lambda^2xy)$ before binding and before any branch wrap. This is neither measured additivity nor a free cure. Composites and quasi-energy exchange with a drive need a microscopic rule.

**Lithium clock.** [Botermann et al., pp. 3–4](https://arxiv.org/pdf/1409.7951#page=4), same source as [LAW-0490](../LAW-0490/source-audit.md). Under a common differential gap law and linear photons, $\nu_p(1-\beta)=H\nu_1,\ \nu_a(1+\beta)=H\nu_2$. Thus $\beta=(\nu_p\nu_2-\nu_a\nu_1)/(\nu_p\nu_2+\nu_a\nu_1)$ independently of H. The MHz readings in order p,a,1,2 are 777210326.98(±1.25), 384225534.98(±1.6), 546455143.0(±.43), 546474960.7(±.43). They imply .338377, consistent with the printed .338. Even swapping the legs gives .338345. At λ=1, $x\simeq7.01545$ gives $\beta_{\max}=.14112$. The model cannot reach the operating point. Even x=7 suffices.

The measured $\sqrt{\nu_p\nu_a/(\nu_1\nu_2)}-1=(1.5\pm2.3)\times10^{-9}$, a .65-error residual for ordinary motion, compares with $\sqrt{1-(\beta\gamma\lambda x)^2}-1$. Two-sided .0125 crossing at λ=.00003657 or $\delta=2.58\times10^{-29}$ s using .338. This is a conditional scale. The differential approximation omits finite transition recoil, level-dependent dynamics and changes to beam calibration. The [erratum](https://doi.org/10.1103/PhysRevLett.114.239902) remains unverified here. The large speed failure is far less sensitive than the small-step endpoint.

**Binding energy.** [Rainville et al.](https://doi.org/10.1038/4381096a) measured hydride ion ratios and capture photons relative to deuterium. [Independent mass reduction](mass-audit.md) · [calculations](masscheck.log). Normal channel residuals +.404 and −1.213 errors for S and Si. Naively inserting neutral masses into F gives individual λ crossings near $3\times10^{-6}$. Correcting at the ion level changes the sign and gives $2.59\times10^{-5}$ and $4.71\times10^{-5}$ with independent D and H inputs. The S minus Si comparison cancels the shared neutron and D calibrations. λ=1 predicts $-2.07\times10^{-6}$ against measured $+1.8040\times10^{-4}$ in $m_uc^2$ units. A positive photon scale cannot reverse the sign. The exploratory worst-correlation small-step crossing is $8.02\times10^{-5}$. Ordinary chemistry, photon standards, composite dispersion and the absence of drive sidebands matter. Assigning ordinary dispersion to composites survives at the price of a new composition rule.

## Three independent laboratory comparisons

**Sodium.** [Gupta et al., Eq. 3 and Fig. 5](https://arxiv.org/pdf/cond-mat/0202452) used symmetric ±2ℏk and stationary components. In the heavy-reference limit the phase magnitude is $8\omega_{\rm rec}T$ with $\omega_{\rm rec}=\hbar k^2/(2m)$. The density-grating signal is a squared sine. It reads an unsigned combination, with spatial overlap and distinct momenta. It does not measure final source recovery. In the second geometry, varying $T_1$ adds time at doubled momentum and corresponding return time at ordinary momentum. For the specified timing and vanishing extra-pulse slope, the ratio is $r_s=(S_{2q}+2S_q)/(2S_q)$. Hence quadratic motion predicts 3, measured 3.06 ± .10. A phase proportional to absolute momentum on those prescribed paths predicts 2, 10.6 quoted errors away. Changing the group velocity also changes path closure, so this latter comparison only tests a phase law on the measured paths. The inferred normalized fourth difference $J=2(r_s-3)/3=.040\pm.067$ is an **indirect** transfer under those assumptions. The actual recoil frequency 24.9973 kHz with 6.7 ppm statistical uncertainty was about 200 ppm below the paper's reference, roughly 30 statistical errors. The authors discuss unequal populations and mean fields. A pure free-particle absolute fit fails. No precision bound from that offset.

**Ions.** [Leibfried et al.](https://www.nist.gov/publications/experimental-demonstration-robust-high-fidelity-geometric-two-ion-qubit-phase-gate) achieved 97% Bell fidelity. [Calcium optical gate](https://arxiv.org/pdf/2105.05828) closes driven motional modes and reports infidelity .0006 ± .0003 without subtraction, giving fidelity .9994 against the separability ceiling .5, under the experimental state preparation and readout assumptions. This challenges independent random local phases on product inputs. It supports the possibility of entangling through transient motion. It measures neither free shared mass M nor the delayed triangle, and does not determine all environmental states.

**Gravity.** [Overstreet et al.](https://par.nsf.gov/servlets/purl/10340035N#page=3) report upper-minus-lower, installed-minus-absent, large-area minus deflection proxies of −125 ± 24 and −182 ± 28 mrad. A zero residual fails at 5.21 and 6.50 quoted errors. The [independent simplified source](gravity-audit.md) misses both points. Their full ordinary calculation fits the large-area data. A macroscopic on/off source can be perfectly distinguishable. No nonzero input-fidelity lower bound and launch-normalized pair of complex fringes is available here. This tests a signed weak-field response, with Newton's G, supplied 3D positions, a laboratory time and conventional potential. No metric dynamics, spin-two field or quantum gravity inferred.

## Literature boundary

[Englert](https://doi.org/10.1103/PhysRevLett.77.2154) and [Nielsen and Chuang](https://arxiv.org/abs/quant-ph/9703032) motivate distinct questions about which-way information and programmable unitaries. [Single-atom recoil](https://pubmed.ncbi.nlm.nih.gov/41418206/) and the 2026 [squeezed slit preprint](https://arxiv.org/abs/2605.28038) make preparation of the reference an experimental variable. Squeezing an open displacement and closing a displacement for every input are different operations. [Dirac walks](https://arxiv.org/abs/1406.1021) and [walk symmetries](https://arxiv.org/abs/1806.03940) predate this calculation. The 2026 [interacting clock analysis](https://arxiv.org/abs/2610.40791) also treats conditional states from a constraint. No claim of priority for a gate, a walk, relational clock or an information inequality. The proposed research comparison links delayed shared recoil, a coherent fourth difference, and a common moving-clock and inertia anomaly.
