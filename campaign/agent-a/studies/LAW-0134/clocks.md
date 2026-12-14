# Study 2 · A common wavefront does not set every clock rate

The strongest proposed clock theorem fails. The part that survives is a useful restricted prediction. Set $g=\mathrm{diag}(-N^2,1,1,1)$, $F_{xy}=B$ and $D=1+B^2/T$. Then $G=\mathrm{diag}(-N^2,D,D,1)$. Use $d\tau=N\,dt$ in the derivation. For a lapse depending only on chart time this change of variable is exact. Positive reparametrization cannot change a count difference. In this background a stationary clock's G lapse has **no magnetic shift**. The transverse spatial standard changes. A genuine lapse change relative to an external worldline would require a second physical reference.

## Uniform field · material clocks

Bare shift-symmetric DBI has no homogeneous restoring force. In a separate scalar cell add a specified pinning potential. For the longitudinal test take $q=\phi/f_0$, with kinetic prefactor $f_0^2\sqrt D$ in the small-gradient limit. Supply a potential density $f_0^2 W\mu^2(1-\cos q)$ and a constant uniform bias. The probe action in proper coordinates is

$$f_0^2\int d\tau dz\,[\sqrt D(q_\tau^2-q_z^2)/2-W\mu^2(1-\cos q)].$$

The equation is sine-Gordon with $m_*^2=\mu^2 W/\sqrt D$. On the ideal infinite line

$$q=4\arctan\left[\frac{k}{\omega_s}\sin(\omega_s\tau)\operatorname{sech}(kz)\right],\qquad
k^2+\omega_s^2=m_*^2.$$

The [residual check](clocks.py) substitutes the full nonlinear profile. Fix $k/m_*=3/5$, $\omega_s/m_*=4/5$ by preparation. The energy per area is $16 f_0^2\sqrt D\,k$ by integration at a zero crossing. This is an exact breather of the supplied probe action. For a finite chamber the tails, a fractional gradient correction of order $f_0^2 m_*^2/T$, coupling to other modes and the energy of the pinning fixture must be bounded. There is no claim of an exact finite-amplitude DBI breather. A pure longitudinal traveling mode without pinning provides a massless control.

A separate exact finite-amplitude homogeneous example follows from $\sqrt D[T(1-\sqrt{1-\phi_\tau^2/T})-V(\phi)]$ at fixed B. For even V and monotone rise to amplitude A the proper period is

$$4\int_0^A\frac{d\phi}{\sqrt{T}\sqrt{1-[1+(V(A)-V(\phi))/T]^{-2}}}.$$

It is independent of D at fixed A. Different preparation at fixed energy rather than amplitude can change A, because energy scales with $\sqrt D$. Pinning and preparation are real assumptions.

For a transverse gauge cavity the fundamental is $\pi/(\ell\sqrt D)$ in BI for fixed coordinate length ℓ. With $W=\sqrt D$ and fixed G length $L=\ell\sqrt D$, a vacuum calibration of $\omega_s=\pi/L$ predicts identical frequencies, both multiplied by N in the chart. Keeping ℓ fixed instead multiplies the gauge rate by $D^{-1/2}$. Holding W at one multiplies the scalar rate by $D^{-1/4}$. Even a perfect common cone permits either change. The two cells need independent preparation and length surveys. Moving mirrors to match the optical length spends work and builds part of the agreement into the experiment.

The named **quartic rival** adds $3P^2/(8T)$ in the field Lagrangian, $P=\mathbf E\cdot\mathbf B$. It preserves static magnetic energy and one polarization at every B. For propagation along x its differentiated symbol gives $n_y^2=D$, $n_z^2=D+3(D-1)\sqrt D/4$. The polarization ratio cancels a common rod and the scalar calibration,

$$\omega_z/\omega_y=[1+3(D-1)/(4\sqrt D)]^{-1/2}=1-3B^2/(8T)+O(B^4/T^2).$$

At $B^2/T=9/16$ the ratio is .8646754023 against one. This is an intentionally amplified rival with QED-like coefficient ratio. Its strength and high-field continuation are not a QED prediction. [64 preparation and mode cases](uniform.csv) · [Physical scale](challenge.md).

## A stronger counterexample within the unpinned action

Use a static supported spatial field $B_z(x)$ with orientation unchanged, instead of prescribing a time-dependent magnetic field without the induced electric field. The background current supplies the curl of the magnetic intensity. Its linear response is assumed zero. At small amplitude use a normal scalar and transverse gauge modes $A_y,A_z$ between the same ideal Dirichlet walls. Work at fixed spatially uniform lapse in proper units. Vacuum speed is one. Expand the determinant. For a perturbation u the quadratic density is $(a u_\tau^2-b u_x^2)/2$.

| Field | a | b | Weight after $ds=\sqrt D\,dx$ |
|---|---:|---:|---:|
| Normal scalar | $\sqrt D$ | $1/\sqrt D$ | 1 |
| $A_z$ | $\sqrt D$ | $1/\sqrt D$ | 1 |
| $A_y$ | $1/\sqrt D$ | $D^{-3/2}$ | $1/D$ |

For example the y wave perturbs the magnetic field along the bias. Differentiating $B/\sqrt D$ gives $D^{-3/2}$. All three have the same speed squared $b/a$. Nevertheless a mode of weight w solves $-(wU')'=\omega^2 wU$. For optical length L, $D(s)=D_0\exp(2hs/L)$ and $D_0=25/16$, the exact eigenfunctions for the y wave are $e^{hs/L}\sin(n\pi s/L)$. Hence

$$\omega_{s,n}=\omega_{z,n}=n\pi/L,\qquad
\omega_{y,n}^2=(n\pi/L)^2+(h/L)^2.$$

The result is exact at linear order in the waves for the specified static profile. The field is smooth and $|\partial_s\log D|/(2\pi/L)=|h|/\pi\simeq0.0308$. Arbitrarily smaller h still breaks exact equality. The external sources, material dispersion and walls have to be controlled. Positive and negative h at fixed $D_0$ are different profiles, with different coordinate lengths $\ell=L(1-e^{-h})/(h\sqrt{D_0})$. Literal reflection changes the initial D too, leaving the spectrum invariant. A second spatial instrument must check that length. This separates a field profile from a relabeling.

**Discriminating measurement.** Measure both polarizations at two harmonics. The gradient contributes a constant difference of squared frequencies across n. A uniform local nondispersive polarization split instead produces a difference proportional to $n^2$. End impedances, material dispersion and an arbitrary spatially varying rival can imitate selected differences. Multiple lengths and profiles are needed for identification.

## Autonomous forecast

Use the same local station for all fields, with nonzero pickup at each tested mode, e.g. an interior tap at $s=L/4$. In a test-coupling limit read positive scalar crossings, integer gauge turns and residual gauge phase in cycles. At the first valid scalar crossing latch the initial counts and phase, write the predicted interval to a protected record, then arm a terminal latch for 1,056 further scalar cycles. No elapsed duration or chart reading is used. The branch, profile, mode and threshold are prepared inputs. Count phase continuously to avoid a modulo-one ambiguity. At completion subtract the initial reading and $1056n$. A calibrated quadrature pair or equivalent phase discriminator is required. For a sign-only fundamental test start at a gauge crest and distinguish the opposite crest from a return to the first one.

For $h=\pm130\pi/4224$, $4226^2=4224^2+130^2$. Predicted unwrapped excesses are

| n | y cycles above $1056n$ | z cycles above $1056n$ |
|---:|---:|---:|
| 1 | 0.5000000000 | 0 |
| 2 | 0.2500443840 | 0 |

Flat h gives zero for both. The [numerical boundary solver](gradient.csv) exponentiates the first-order mode equation and zeros the far endpoint independently of the analytical frequencies. All 324 sign, mode, phase-offset, error and lapse cases meet the total ±1/32 cycle budget. One sufficient allocation is 1/128 at each endpoint and 1/64 accumulated drift. The latter requires fractional stability of order $1/(64\cdot1056 n)$ over the run. Twelve-bit interval counters suffice in these tests. Initial phase offsets cancel for a stationary eigenmode. Independent launch spacing is allowed only after settling and before arming. Reverse crossing conventions must be relabeled. A changing background, multimode beating, altered readout, a missed wrap or a late turn-on can destroy the guarantee.

Conditional on the calibrated class, a valid start, complete counting and the stated errors, success has probability one for any distribution supported there. The [ten named fault cases](attempts.csv) give three hits, two silent-model errors (one lost wrap, one wrong profile), two failed starts, one veto, one missing record and one unresolved silence. Zero placeholders on absent results are ignored. These constructed cases are not frequency estimates. No external timeout converts silence to failure. Measurement backreaction, excitation energy, bias supply, counter logic, archives and reset are unpriced resources. The phase formula models readings, not a physical implementation of a noiseless counter. A predictive policy without time input still leaves the Lorentzian dynamics and orientation supplied.
