# A spacelike measurement fixes pulse work and bounds decoherence

[Independent design and extension](bathplan.md) · [Detector calculation](bath.py) · [Scores](bath.log) · [Shared generator](protocol.md)

**One setting transfers exactly.** The static susceptibility at spatial wave number 2 predicts the mean work delivered to a spatially uniform Gaussian bath by a force that decays as $\exp(-2t)$. Two calibrated response matrices bound the quantum visibility of the same experiment sharply if the bath temperature is known. A second pulse distinguishes systems with identical calibration and identical first-pulse work. This is a proposed conditional test of the mediator law.

## The work source

In a periodic volume $\mathcal V$ normalize each real uniform mode as $Q_j=\mathcal V^{-1/2}\int_{\mathcal V}\phi_j\,d^3x$. Supply the same relativistic dispersion as in the spacelike experiment, with a box admitting wave number 2. Prepare the modes with free Hamiltonian
$$
 H_0=\tfrac12\sum_j (P_j^2+m_j^2 Q_j^2)
$$
in an independent Gaussian Gibbs state at common T. Use $\hbar=c=k_B=1$ and the common mass unit. A two-level system, initially uncorrelated and in the positive x state, applies opposite sources to the modes depending on its z branch,
$$
 H_\pm=H_0\mp\frac{\lambda}{2}f(t)\sum_j m_j (v_j^t u)Q_j,
 \qquad f(t)=\theta(t)e^{-2t},\qquad \lambda=4.
$$
Here u is a real unit vector in the calibrated J coordinates. The drive is a normalized zero-mode source, hence its local density carries $1/\sqrt{\mathcal V}$. With dimensionless v, λ has units of the square root of energy before numerical conversion. Assume the qubit's free phase is known, the coupling diagonal in its energy basis, and a classical pump with no extra record of the qubit. Any direct quadratic contact energy must be accounted for separately. A clock switches and shapes the pulse. A spatial standard prepares the sinusoidal calibration. Equating their numerical scales uses the supplied cone speed. No spontaneous switching, absolute standard, or autonomous detector follows.

Let $\widehat f(m)=\int f(t)e^{imt}dt$. In the interaction picture $Q_j(t)=(a_j e^{-im_jt}+a_j^\dagger e^{im_jt})/\sqrt{2m_j}$. Commutators of the drive at different times are scalar, so ordering contributes the same phase to both branches. Their displacements are opposite with magnitude $|\alpha_j|=(\lambda/2)\sqrt{m_j/2}|v_j^t u|\,|\widehat f(m_j)|$. A simultaneous sign reversal has no effect. A centered thermal Gaussian quadrature has variance $\coth(m_j/2T)/2$ in oscillator units, obtained by summing the geometric occupations. Its characteristic function for a displacement $2\alpha_j$ is $\exp[-2|\alpha_j|^2\coth(m_j/2T)]$. Use the limit 1 for the hyperbolic factor at T=0.

The excess energy is the pump work after the interaction has turned off. Each branch adds $m_j|\alpha_j|^2$. For the prescribed pulse, $|\widehat f(m)|^2=1/(m^2+4)$. Thus, writing $B=C(0)$ and $F=C(-4)$,
$$
 W=\frac{\lambda^2}{8}u^t F u,\qquad
 -\log\frac{\mathcal C}{\mathcal C_0}
 =\frac{\lambda^2}{4}u^t G_T u,\qquad
 G_T=\sum_j v_j v_j^t\frac{m_j\coth(m_j/2T)}{m_j^2+4}.
$$
The work rule uses the factor $m_j^2/(m_j^2+4)$ on both sides. A mode-dependent propagation speed, different pump normalization or frequency-dependent vertex can break it. Conditional bath evolution is a unitary displacement, so the branch entropy stays fixed. In isolation the added energy remains recoverable with branch knowledge. Calling it irreversible heat would require an additional process. In the ideal qubit the final eigenvalues are $(1\pm\mathcal C/\mathcal C_0)/2$ and give its entropy directly.

## Sharp matrix interval

For this calculation use $x=m^2/(m^2+4)\in[a,b]=[4/5,16/17]$, related to the [completion variable](comp.md) by $y=2x-1$. Write $g_T(x)=m\coth(m/2T)/(m^2+4)$ with $m=2\sqrt{x/(1-x)}$, and $Y=B^{-1/2}F B^{-1/2}$ restricted to the support of B. Then
$$
 \frac{g_T(a)(bB-F)+g_T(b)(F-aB)}{b-a}
 \ \preceq G_T\preceq\
 B^{1/2}g_T(Y)B^{1/2}.
$$
The lower kernel gives the **upper** visibility. The left kernel is realized by splitting the weights into $(bB-F)/(b-a)$ at 4 and $(F-aB)/(b-a)$ at 8, factoring each positive matrix into rank-one terms. For the right kernel diagonalize Y and assign $B^{1/2}w_i$ to each eigenvector $w_i$ with mass determined by its eigenvalue. Both constructions preserve the full matrices, including off-diagonal elements. The same two spectra attain the extrema at every temperature.

**Proof.** For T>0 expand the periodic Green function of $-\partial_\tau^2+m^2$ on length $1/T$. At zero separation the image sum of $e^{-m|\tau|}/(2m)$ is $\coth(m/2T)/(2m)$. The Fourier sum is $T\sum_{n\in\mathbb Z}(m^2+4\pi^2n^2T^2)^{-1}$. Equating the two gives
$$
 g_T(x)=\frac T2(1-x)+4T\sum_{n\ge1}
 \frac{x(1-x)}{4x+(2\pi nT)^2(1-x)}.
$$
Each rational term with frequency squared z is the parallel sum of $x/z$ and $(1-x)/4$. For positive matrices P,Q the parallel sum has quadratic form
$$
 r^t(P^{-1}+Q^{-1})^{-1}r
 =\min_{p+q=r}\left(p^t Pp+q^t Qq\right)
$$
by completing the square. It is concave, so the scalar secant is a lower bound. The columns of the matrix with rows $v_j^t B^{-1/2}$ form an isometry on the support. Compress the diagonal matrix of x by this isometry to obtain Y. Restricting the two minimization vectors to its image raises the minimum and gives the upper bound term by term. The series converges on this compact interval and the zero-temperature limit preserves both inequalities. The high-temperature expansion begins with $G_T=(T/2)(B-F)+F/(6T)+O(T^{-3})$, explaining the narrowing at high T.

## What could distinguish the spectra?

For one channel with $B=1,F=.9$, compare squared weights 7/24 and 17/24 at 4 and 8 against unit weight at 6. At T=0 both absorb **1.8**, yet the normalized visibilities are **.567414** and **.548812**. At T=5 they become .327555 and .327190. A temperature change can mimic a visibility change at fixed response.

For a square pulse of duration π/2, $|\widehat f(m)|^2=4\sin^2(m\pi/4)/m^2$. Both endpoints refocus exactly with W=0. Mass 6 has W=8 and visibility $\exp(-8/3)=.06948345$ at T=0. With 32 ideal independent preparations reject the endpoint mixture on at least one negative x record. Its size is zero and power .999999998 for these two point hypotheses. With a +.002 pulse-length offset under both hypotheses the size becomes .001748 and power remains above .99999999. Extra contrast loss or misidentification would spoil the ideal null. The second pulse uses a different pump budget and distinguishes the systems even by work. Neither the matched work nor the two static readings fix the complete noise spectrum.

[Output](bath.log) includes four temperatures, all pulse cases and both hypotheses. Values below $10^{-12}$ in the scalar table print as zero. Quadrature and the 36-level oscillator truncation agree with the analytic readings within $10^{-10}$ where tested. Eight levels miss by as much as .000387. Tests on 128 noncommuting three-channel examples check the matrix interval and both attaining measures. They are numerical checks of the calculation, with no inference of experimental power for a real detector.

## The same source as the decay study

After the independent design I received the [12-mode generator](protocol.md). Here u is the first source vector $e_0$ and X is clamped. This explicitly drives the normalized J channel with an external source. Imposing X itself at amplitude 2 would give J amplitude .2 and a factor .01 in W and in the visibility exponent. The two κ choices have identical first rows of V. Full calibration also gives equal directional extrema because the two matrices change by an invertible congruence leaving that probe fixed.

|Probe|Work|Normalized visibility at T=0|
|---|---:|---:|
|Exponential, B₀₀=1 and F₀₀=.86917979505 alone|1.7383595901|[.50945832,.52804146]|
|Exponential, both complete calibration matrices|1.7383595901|[.50968533,.52804146]|
|Exponential, actual twelve modes|1.7383595901|.52783663|
|Exponential, dynamical X and twelve modes|1.7402474875|.52642400|

For **dynamical X** let the independent pump still drive the mediator source $e_0$. Keep the other five source operators clamped and retain only the quadratic X mixing. For $h=.1$, choose bare squared mass $b_X=4+h^2C_{00}(4)$ to fix the light pole at 2. Integrating the coupled linear equations in either order gives the dressed response
$$
 \widetilde F_{00}=F_{00}+
 \frac{h^2 F_{00}^2}{8+h^2[C_{00}(4)-F_{00}]}.
$$
The light mode is now outside [4,8]. Applying the original mass interval directly to dressed poles would be erroneous. Work is $\lambda^2\widetilde F_{00}/8$ and decreases with $C_{00}(4)$. The response function at +4 is $x/(2x-1)$, a constant plus a positive reciprocal of a positive affine function. Its compression bound is reversed from the concave case, as proved by the Schur complement or [matrix completion](comp.md). This yields a sharp work range [1.74024748692,1.74024754611] **only for exact inputs**. Independent diagonalization of all 13 modes gives the last row and confirms the shifted work. Other interactions, widths and receiver backreaction beyond this quadratic coupling remain outside this test.

These results concern the symmetrized force readout of a specified thermal state. A metric noise tensor would additionally require the gravitational coupling and a conserved stress operator including the pump. No cosmological amplitude is inferred. The background time, periodic box, spatial uniformity, temperature, external preparation, clock, speed and phase gain are supplied. A fundamental metric reproducing the same records is allowed.
