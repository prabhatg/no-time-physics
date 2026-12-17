# What can a receiver and a work meter distinguish?

## Local signals at fixed hidden count

**One ring per face.** This is the smallest proposed model, not a fit to α. [Agent B #392](https://github.com/prabhatg/no-time-physics/pull/392) correctly notes that identifying h with inverse probe energy and $\alpha^{-1}$ with a positive constant times $h^{-8}$ fails spectacularly. Over 5.25 decades that predicts a factor $10^{42}$. For scale only, the [2025 PDG electroweak review, section 10](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-standard-model.pdf) gives $\alpha(0)^{-1}=137.035999166(15)$ from the electron moment and $\hat\alpha^{(5)}(M_Z^2)^{-1}=127.930\pm.008$ in the modified minimal subtraction scheme. The latter is scheme dependent and zero momentum is not the electron mass. This is a conditional scale check, not a fit to an electromagnetic running curve. A regulator count need not be an observable momentum. We hold N fixed. Larger tori check image and quadrature errors. They do not refine the physical lattice spacing to zero.

Let $w_i$ be the positive normal frequencies in J units, $g_i$ the squared coefficients of the square generator in the mass coordinates of [dynamics](dynamics.md), including volume normalization. Omit zero modes. The kick $W=\exp(i j^\dagger A_*)$ has j the four signed links of a unit square. Write $\tau=Jt$. At displacement r the mean changes in circulation and its derivative are
$$
 A_r(\tau)=\sum g_i\cos(k_i\cdot r)\sin(w_i\tau)/w_i,\qquad
 E_r(\tau)=\sum g_i\cos(k_i\cdot r)\cos(w_i\tau).
$$
This defines the sign of E, a circulation derivative, not the canonical displacement P used in the heat proxy. These expectation differences use identically prepared vacua. There is no postselection. Commutators give the same retarded kernel, with positive branch weights $g_i/(2w_i)$. The symmetrized vacuum spectrum has the same cosine weights. A gradient does not contribute to a closed path. [All localized responses](record.log) include offsets 0,1,3,6,7. Periodic wrapping makes 7 a nearest neighbor on the 8 cube.

**Strict locality fails.** On the infinite cover form the mean of the two parallel loops six and seven cells away. [Integer recurrences](exact.py) compute $E^{(2m)}(0)$ by repeated application of $-B^\dagger P B L_f$ to n. Only finitely many faces enter each coefficient. Terms through m=3 vanish. At m=4 the coefficient before division by 8! is 1/128. For $\tau=1/4$, using $\sum g_i=9$ and $w_i\le4$, the tail beyond m=12 is at most $9/(26!)\cdot756/755$. The [rational sum](exact.log) gives a positive response $2.78124104055\times10^{-12}$ with truncation bound $2.24\times10^{-26}$ before decimal rounding. The double-precision spectral sum suffers cancellation at this scale. This is earlier than a hard arrival front. More generally a finite receiver in this bounded linear band has an analytic impulse response. Zero on any open early interval forces zero everywhere. There can still be rapid decay outside a propagation region, as distinguished in [harmonic lattice locality estimates](https://arxiv.org/abs/0712.3820). No claim about relativistic causality in nature follows.

**Finite resolution.** After the first two-loop scores we [froze](fixed.md) an illustrative mean-response threshold. Average the same receiver with unit total weight at x=6,7 and over a W×W transverse square. The early window is 0 through 2. Require magnitude below $10^{-7}$ throughout and at least .001 at 12. The footprint is a resource, with simultaneous access to the specified currents and a supplied schedule. At L=64 the [results](aperture.log) are

| Width | Loops | Early upper estimate | Delayed response | Single-preparation vacuum RMS |
|---:|---:|---:|---:|---:|
| 1 | 2 | 3.0022e−7 | .04539891 | 2.07554 |
| 3 | 18 | 1.9326e−7 | .00918649 | .41212 |
| 5 | 50 | 6.3548e−8 | .01244687 | .22251 |
| 7 | 98 | 3.2714e−8 | .00435907 | .15175 |
| 9 | 162 | 1.9828e−8 | .00057937 | .11502 |

Only 5 and 7 pass among odd widths through 15. At width 5, resolving a known-baseline mean with ideal standard error $10^{-7}$ would require about $4.95\times10^{12}$ independent vacuum preparations. A separate noisy reference comparison requires more. These are calculated sensitivities, not shots acquired. The aperture mask is a correlated sum. Its squared magnitude multiplies each E variance $g_i w_i/2$. Independent-loop averaging would give the wrong noise.

For the early check, Taylor-expand through order 48 with residual at most $9\cdot8^{50}/50!$. On each .001 cell interpolate E at its endpoints and two equally spaced interior nodes. The cubic Bernstein control values bound the interpolant. The remainder is at most $9\cdot4^4(.001)^4/24$, plus at most six times the Taylor error from converting node values to controls. This is a floating-point comparison without a certified rounding bound. L=32 and 64 agree to 1e−8. This receiver addresses the regular array only. [LAW-0177's Poisson point failure](../LAW-0177/math/noise.md) and fixed-volume random-order question are distinct.

## Phase versus energy

For the unit impulse let $\mu_i=g_i/(2w_i)$, $S(\tau)=\sum\mu_i\sin(w_i\tau)$ and $\sigma=\sum\mu_i/2$. These follow from displacement of each oscillator by $i\sqrt{\mu_i}$ in a real basis. With the [previous paired rails](../LAW-0178/analysis.md) the splitter and receiver are the same four-port reflection. Scanning a relative phase φ gives probabilities $(1\pm\Re[e^{i\phi}\mathcal A])/2$ for the two bright outputs, other outputs zero. The denominator is all ideal preparations including both bright outputs. For one impulse against vacuum $V_e=\exp(-e^2\sigma)$. The attained L=64 values at e=1,2 are .29938455 and .00803374 compared with .11950224 and .000203941 previously. They change because both the inertia and spectrum changed. A classical Gaussian phase can match the static visibility.

A kick followed by its inverse yields
$$
 \mathcal A(\tau)=\exp[-\sum\mu_i(1-\cos(w_i\tau))-iS(\tau)],\qquad
 \Delta H/J=2[S'(0)-S'(\tau)]=\sum g_i(1-\cos(w_i\tau)).
$$
The derivative is with respect to supplied dimensionless time. It needs a phase reference, local sampling and unwrapping. The old three-sample estimate $S(1)-[S(\tau+1)-S(\tau-1)]/2$ gives .893042 at one, versus 12.258241 here. Even doubling it to match a derivative convention fails. A finite difference inserts a sinc weight, and there are populated modes above π. An arbitrary positive rescaling of all energies must also confront the measured frequency scale. [Real-space check](mechanical.py) constructs every incidence on the 8 cube without the six-mode reduction, evolves by the sparse Hamiltonian exponential and reads the summed kinetic and strain costs after subtracting the kick. All nine times agree with the spectral energy within 1e−8 on that cube. This is independent numerical evaluation, not independent physical calorimetry.

## A work reservoir with recoil

The [endpoint test](ward/README.md) incorporates compensating charges at the battery. Here the source is neutral and the impulse closed. It supplies an additional, translationally invariant work meter. Choose a mobile support on primal vertices with dispersion $\epsilon(p)=2J\sum(1-\cos p_a)$, initially at momentum zero, a ready level b above its spent level, and real g. The new support dispersion is an apparatus input. Use
$$
 H_{tot}=H+\epsilon(\hat p)+b|r\rangle\langle r|
 +g\sum_x |x,s\rangle\langle x,r|\otimes W_x+\mathrm{h.c.}
$$
The adjoint applies only to the transition term. $W_x$ is the translated impulse or, in a separate controlled comparison, the complete echo displacement. The Hamiltonian is constant and gauge invariant. Translating the emitter and field together leaves it unchanged, hence the support recoils with minus the total crystal momentum of the excited modes modulo reciprocal lattice vectors. The exact ledger is $\Delta\langle H+\epsilon\rangle+\Delta\langle H_{int}\rangle=b\Pr(s)$ from the prepared input. A controlled echo in this matrix element is not two spontaneous hops of a freely recoiling support.

**Transition spectrum.** Acting once with the off-diagonal block gives independent Poisson numbers with means μ for the kick or $2\mu_i(1-\cos w_i)$ for the unit-delay echo. The field and support energies are correlated. For total mode momentum K the characteristic function is $\exp[\sum\mu_i(e^{ik_i\cdot a}-1)]$. Its energy derivative or a direct Poisson moment yields the mixed covariance. At N=1 on 64³, [calculation](recoil.log) in J units gives

| Transition | Field | Recoil | Total mean | Total variance |
|---|---:|---:|---:|---:|
| Identity | 0 | 0 | 0 | 0 |
| Square | 4.5 | 5.496710 | 9.996710 | 24.255262 |
| Controlled echo | 12.258241 | 5.985016 | 18.243257 | 41.543390 |

These are matrix-element-weighted spectral costs, **not** the unconditional output energies at an arbitrary observation time. For $J=1$ and total transition cost X, Taylor expansion of the spent probability gives $g^2 t^2+Q(b)t^4+O(t^6)$ with $Q(b)=-g^2[4g^2+\mathbb E(X-b)^2]/12$. This follows by squaring the first three off-diagonal terms in the joint propagator on the initial eigenstate, including the reverse rotation. Thus $3[Q(1)-Q(-1)]/g^2$ would read the mean without using interferometer phase. The two settings exchange level ordering. [Scores](recoil.log) check moment algebra at g=.25. No experimental short-time fit was performed. A clock and reversible level control must be included for such a measurement.

**Finite battery.** Normal-mode energy measurement has unbounded support. At a decoupled end, available work ≤B restricts a conserved, initially bounded system to the corresponding energy subspace. The best squared overlap with the ideal target is at most its mass in that subspace. On L=8 the [binned calculation](battery.log) gives ideal field-only tail .74913 to .74934 above B=8 after reversal and .002638 to .002650 above 32. Gaps are rounded down and up, total count above 64 omitted with probability below 1e−14. The numerical allowance is 1e−11 without interval certification. Nonnegative recoil can only tighten a total energy budget. A sharp source can also retain which-energy information. A coherent reference alleviates that record cost without creating energy.

**Which quantity gravitates?** A lapse multiplying the whole generator selects the full ledger including recoil, battery and interaction. It gives zero change in total uniform source during an isolated exchange. Relative to adding a lapse-dependent conserved term unseen in flat tests, this is an extra postulate. A local gravitational response would require a spatial stress variation, recoil flux and redshift experiment. The [three prior energies and vacuum sums](vacuum/README.md) test that distinction explicitly. A heat proxy computed in a ground state cannot select among generators with the same vacuum.
