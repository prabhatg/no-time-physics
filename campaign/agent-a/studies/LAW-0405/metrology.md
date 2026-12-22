# Independent metrology challenge • what enters the two recoil estimates?

I checked the published pulse descriptions against the proposal in the [direction note](../../direction-0404/recoil.md). These are leading sensitivity equations. No individual shot record, optical field map or unpublished laboratory likelihood was fitted.

## Measured fringes

**Cs.** [Parker et al., Fig. 2 and Eq. (1), pp. 3–5](https://arxiv.org/pdf/1812.04130#page=4) give the simultaneous conjugate interferometer signal up to overall sign,

$$
\Phi=16n(n+N)\omega_r T-2n\omega_m T,\quad
\omega_r=\hbar k^2/(2m),\quad \Phi=0\ \Longrightarrow\
\widehat{\hbar/m}=\omega_m/[4(n+N)k^2].
$$

They vary pulse separation T and use Bragg order n=5 with N=125–200 Bloch oscillations. The measured quantity is a differential phase versus a laser frequency setting. An additive T-independent diffraction phase produces a frequency bias proportional to 1/T. A phase proportional to T instead survives this extrapolation. A fractional calibration error in k enters the reduced estimate with coefficient −2 at fixed frequency setting.

**Rb.** [Morel et al., Nature 588, 61–65 (2020)](https://doi.org/10.1038/s41586-020-2964-7) report a recoil velocity. The [same authors' companion study](https://arxiv.org/pdf/2006.14354#page=2), Fig. 1 and Eq. (1), gives the four Raman pulses and Doppler term. Its [p. 7 and Fig. 10](https://arxiv.org/pdf/2006.14354#page=7) discuss 500 Bloch oscillations between the Ramsey sequences, velocity-dependent phase, laser power ramps and transverse selection. The explicit four-spectrum estimator for this method appears in [Bouchendira et al., Fig. 2 and Eq. (4)](https://arxiv.org/pdf/1012.3627#page=2). For optical angular wave numbers $a=k_1+k_2$ and $b=2Nk_B$, it averages $2\pi|\delta_{\rm sel}-\delta_{\rm mes}|/(ab)$ over reversals, with detunings in cycles per second. Here $k_B$ is a Bloch laser wave number. Conventional reduction uses $\Delta\omega=a\Delta v$ and $\Delta v=b\hbar/m$. Populations versus detuning locate fringes. Detection by time of flight need not give an independent precision measurement of distance divided by time. I used the companion and predecessor for these method details, without assuming their entire correction budgets apply to the 2020 result.

## A concrete ambiguity before adding laboratory errors

Consider a restricted momentum-ladder readout. Light labels a transition by angular wave number $a$. Let a kick carry mechanical impulse $\kappa_p a$ and the free kinetic angular frequency be $F(p)=p^2/(2m\kappa_E)$. Assume instantaneous kicks, unchanged optical phase labels, state-independent kinetic mass and no path-dependent losses. Under these assumptions the Raman resonance shift between the two pairs is a mixed finite difference,

$$
F(p+\kappa_p b+\kappa_p a)-F(p+\kappa_p b)-F(p+\kappa_p a)+F(p)
=\frac{ab}{m}\frac{\kappa_p^2}{\kappa_E}.
$$

The velocity-independent internal transition cancels. The Cs recoil term in the same quadratic ladder has $\omega_r=k^2\kappa_p^2/(2m\kappa_E)$. In this response model both angular estimators read $\kappa_p^2/(m\kappa_E)$. Multiplication by $2\pi$ converts to the conventional h/m summaries. A common change $(\kappa_p,\kappa_E)\mapsto(\lambda\kappa_p,\lambda^2\kappa_E)$ leaves the two kinetic readings invariant while changing their intended action ratio by $1/\lambda$. Even a perfectly measured cross-species ratio cannot detect a common deformation of this kind.

**Scope.** This is an estimator ambiguity, not a complete dynamical rival. A modified pulse law can change diffraction amplitudes, wave-packet positions or the Doppler response. In particular this ladder gives $\partial_p[F(p+\kappa_p a)-F(p)]=(\kappa_p/\kappa_E)a/m$. Imposing the usual Doppler slope $a/m$ with an independently known mechanical $v=p/m$ already forces equality for nonzero a. One cannot both keep the standard Doppler inversion and claim that this same inversion independently probes the split.

## What a new observation must supply

For a freely propagating, narrow-band matter wave, let q be the **actual spatial phase gradient** and $\omega(q)$ the frequency of that same branch. Stationary phase gives $v_g=\partial_q\omega$. Thus $\Delta\omega/\int v_g\,dq=1$ on any interval of nonzero denominator, even for nonquadratic dispersion. Imaging the same envelope checks pulse transfer and group propagation, but does not independently measure mechanical impulse. If q instead labels the *optical* kick, the transfer from this label to the matter phase gradient is itself an unknown. A hidden support, finite beam curvature or pulse selection can change that transfer.

An independent challenge needs momentum balance at the source, supports and outgoing field, or a separately calibrated mechanical force and inertial response. Use a nonzero one-sided interval with both signs repeated, map the optical phase across the occupied cloud, record rejected atoms, vary pulse duration and number, and cross species with apparatus. Require a physical rival to predict those outputs along with the fringes. A same-data numerical derivative of the fringe phase is never the missing channel.
