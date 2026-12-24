# What one wavelength can afford

## The scale test comes first

Use the locked global branch of [LAW-0456](../LAW-0456/lump.md), $S_\pm=F e^{\pm i\varphi}/2$, Lorentzian signature $(-+++)$, $c=\hbar=1$. Take the shift to be exact with period $2\pi$ and elementary charge one. The locks, the unit charge representation and a common metric are assumptions. The spatial equation exchanges equal and opposite phase torques between neighbors. It conserves the current and the full stress tensor in the continuum.

$$
{\cal L}=-\tfrac12(\partial F)^2-\tfrac12 F^2(\partial\varphi)^2
-\tfrac12\mu^2 F^2[1+b(1-F^2/v^2)^2].
$$

Require vanishing incremental stress trace in the zero-pressure bulk as in 0456. Since $dp/d\rho=b/(1+b)$ there, this supplies one condition equivalent to $b=1/2$. The free mass is $m_0=\sqrt{3/2}\mu$. Use dimensionless coordinates $\mu(t,\mathbf r)$, amplitude $f=F/v$, $x=f^2$ and frequency $w=\dot\varphi/\mu$ with the dot here in physical time. In the following equations lengths, charges, energies and densities are normalized.

$$
R_{\rm phys}=R/\mu,\quad Q_{\rm phys}=(v/\mu)^2Q,\quad
M_{\rm phys}=v^2 E/\mu,\quad n_{\rm phys}=\mu v^2 n,\quad
\rho_{\rm phys}=\mu^2 v^2\rho .
$$

**Two dimensionful inputs** $\mu,v$, equivalently one energy and one dimensionless ratio. Neither follows from the bulk sound speed. A quantum of phase charge needs a chosen compact symmetry and normalization. Integer rounding is negligible only for many physical quanta. The classical profile does not fix this conversion.

**Dimensionless budget.** At fixed units and charge convention the closed formation attempt supplies at least five numbers or equivalent conditions, counting $b$, $v/\mu$, one cube per ball, unit capture and initial yield $Y_Q$. Treating the claim that the population exhausts dark matter as a separate fraction adds a sixth. The exact sextic, peak rule and circular initial branch are functional or discrete assumptions. The history calculation additionally needs a seed threshold, spectrum and phases, plus a background. No fitted numbers. Three inherited conditional outputs are $c_s^2=1/3$, $\Delta/m_0=2$ and bulk $M/(m_0 Q_{\rm phys})=\sqrt{2/3}$. Three diagnostic ratios or locations here are $x_c$, the minimum collection multiple and the asymptotic wave-number ratio. They are correlated predictions of stipulated dynamics. Zero absolute scales or cosmic abundances derived.

## A clock made of rotations

For a uniform circular solution the radial equation fixes $w^2=W=3/2-2x+3x^2/2$. Write $B=4x-6x^2$ and $D=4W-B=3+3(2x-1)^2$. Its charge, energy and pressure are

$$
n=x\sqrt W,\qquad \rho=x(3/2-3x/2+x^2),\qquad
p=x^2(x-1)/2,\qquad h=\rho/n .
$$

A radial and a tangential perturbation proportional to $\exp(\gamma t+i\mathbf k\cdot\mathbf r)$ have diagonal terms $q+z-B,q+z$ with $q=k^2,z=\gamma^2$ and antisymmetric mixing $2w\gamma$. Thus

$$
(q+z)(q+z-B)+4Wz=0,\qquad
16Wz=B^2-[2(q+z)-B]^2 .
$$

Since $D>0$, exactly one positive root exists for $0<q<B$, requiring $0<x<2/3$. The fastest wave has $\gamma_*=B/(4\sqrt W)$ and $k_*^2=B/2-\gamma_*^2$. A putative breakup clock measures log amplification per phase radian $\gamma_*/w=B/(4W)$. It has a unique maximum at $c=x_c=(3-\sqrt5)/2$ by the identity

$$
 B(c)W(x)-B(x)W(c)=(9-6c)(x-c)^2 .
$$

This is an extremum of an instantaneous rate. There is no mathematical reason for nonlinear breakup to occur there. The sharp hypothesis assigns a number distribution proportional to $\delta(Q-Q_{\rm cell})$, where $Q_{\rm cell}=n(2\pi/k_*)^3$. An energy test can reject the assignment without choosing a cosmic normalization.

## An isolated ball at exactly the same charge

The homogeneous cell starts at rest, and the proposed sphere ends at rest in vacuum. In a closed patch without external work, including positive outgoing energy and any recoil gives the necessary inequality $E(Q)\le hQ$. A sphere has no net momentum. Anisotropic radiation needs balancing momentum, further raising the energy cost. Homogeneous cosmological work up to the endpoint is included separately. Contact between neighboring walls, pressure work during separation, influx or a charged remnant changes the proposed process.

At $w^2=1+\epsilon/2$ solve

$$
 f''+2f'/r=\tfrac12 f[(1-f^2)(1-3f^2)-\epsilon],
 \qquad f'(0)=0,\quad f(\infty)=0,\quad Q=4\pi w\int f^2r^2 dr .
$$

[radial.py](radial.py) adapts the 0456 profile solver. With integrated gradient energy $G$, potential $V$ and rotation $T=wQ/2$, fixed-charge dilation gives $G+3(V-T)=0$ and $E-wQ=2G/3>0$. The stationary Lagrange multiplier gives $dE/dQ=w$, so $d(E/Q)/dQ=-2G/(3Q^2)<0$ on a smooth branch. Splitting into smaller positive balls on that same branch cannot help. Free positive quanta cost $\sqrt{3/2}$ each. The computed ball costs less than free quanta yet more than the initial condensate. Other branches, oppositely charged fragments, wall fermions, evaporation and cosmological lifetime require new checks.

[Results](birth.log) from [birth.py](birth.py) bracket the dense branch in $\epsilon=0.07$ to $0.65$. Repeat key inversions with 401 then 801 starting points, tolerances $10^{-6},10^{-8}$, outer tails 34 then 45 decay lengths, 16,001 quadrature samples and relative virial error below $10^{-6}$. Half radius means half central charge density.

|$x$|$Q_{\rm cell}$|Required charge|Minimum volumes|Largest allowed $k/k_*$|Growth at boundary / peak|
|---|---:|---:|---:|---:|---:|
|0.333333|489.53|688.20|1.406|0.893|0.982|
|0.381966|568.07|974.18|1.715|0.835|0.959|
|0.540000|1463.70|3784.66|2.586|0.729|0.891|

At the optimum the missing energy is $11.9841\,v^2/\mu$. Two volumes suffice energetically. A 4.09% slower growing wave on the long side reaches the threshold. Inverting the branch with 41 then 81 samples and scanning $0.10\le x\le0.666$ gives a numerical exclusion interval approximately $(0.25895,0.63892)$, worst near 0.54013. Direct endpoint inversions give ratios within $7\times10^{-7}$ of unity. This is a numerical scan of the specified branch. Passing this test cannot establish formation.

For large charge, $Q_{\rm phys}\simeq4\pi R_{\rm phys}^3\mu v^2/3$ and $M_{\rm phys}\simeq\mu Q_{\rm phys}+4\pi R_{\rm phys}^2\sigma$ with planar tension $\sigma=\mu v^2\sqrt b/4$. Geometric area per mass alone cannot determine scattering, absorption or lensing.

## A rival that matches every unstable wave

Add $\eta\mu^2v^2 x(1-x)^2P(x)/4$ to the potential with $y=3x-2$ and $P=[\max(0,4y(1-y))]^4$. The deformation and its first two derivatives vanish throughout the instability interval and at the dense bulk point. It preserves the circular spinodal history from onset, the vacuum particle and bulk linear data. It can change the prehistory and the nonlinear wall. Stationarity at fixed charge makes the first variation of energy the spatial integral of the added potential per unit $\eta$. At 568.075 it is **+0.46197** in normalized energy. At $\eta=4$ the planar tension ratio $2\int_0^1(1-x)\sqrt{1+4P(x)}\,dx$ is **1.06156**. This one-parameter, piecewise smooth effective rival extends the 0456 small-oscillation counterexample to the entire growing band. A wall measurement is independent information.
