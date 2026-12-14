# A charged membrane that heats a neutral sector

**CONDITIONAL effective construction.** Use units ℏ=c=1, signature −+++, Einstein gravity, ordinary minimally coupled visible matter, a constant offset and N independent three-form potentials. Introduce topological momenta $f_i$, oriented charged membranes with induced metric γ, and a dark massless scalar χ. Add
$$
\sum_i\left[\int f_i\,dC_i-\frac12\int f_i^2\,dV-\sigma\int_{\Sigma_i}dA+e\int_{\Sigma_i}C_i\right]
-\int dV\left[\frac{Z}{2}(\partial\chi)^2+\frac{\lambda_\chi}{4!}Z^2\chi^4\right],
\quad Z=\exp(\kappa\sum_i f_i/e).
$$
Use closed worldvolumes or boundary data with zero gauge variation. In homogeneous domains rescale χ by √Z. Across a wall it is χ that is continuous. This is a low-energy thin-interface model with a preferred initially excited flux state. See the [Brown–Teitelboim flux mechanism in Bousso and Polchinski](https://arxiv.org/pdf/hep-th/0004134) and the [earlier flux and HT audit](../LAW-0167/micro/README.md).

**VERIFIED variation.** Variation in C fixes df to the oriented wall current, with orientation chosen for $e\to0$ in f. Variation in f fixes dC including the χ derivative of the bulk Lagrangian. The topological terms have no metric stress. The vacuum stress is $-g_{\mu\nu}\sum f_i^2/2$ and each gap is $\Delta=e^2/2=b\rho_c/N$. In a smooth wall regulator, varying by a compactly supported diffeomorphism and integrating by parts gives
$$
\nabla_\mu(T^\mu{}_{\nu,\chi}+T^\mu{}_{\nu,\mathrm{wall}})
=\partial_\nu \sum_i f_i^2/2 .
$$
The wall embedding equation is essential. Dropping its recoil while retaining an arbitrary noise current would break the identity. The zero flux state admits no lower step. A finite cascade gives irreversible shot fluctuations on top of a falling mean, with no stationary replenishment. The HT momentum can stay constant throughout.

## Rate, energy and momentum

**CONDITIONAL nucleation.** With an empty cold bounce, [thin-wall tunneling](https://doi.org/10.1103/PhysRevD.15.2929) gives $B(R)=2\pi^2\sigma R^3-\pi^2\Delta R^4/2$. Thus $R_0=3\sigma/\Delta$, $B_0=\pi^2\Delta R_0^4/6$. A nominal prefactor $R_0^{-4}$ requires $B_0+\ln B_0=\ln(\pi^2\Delta/(6H_*^4))$ for Γ=H*⁴. With H*=2.2×10⁻¹⁸ s⁻¹, reduced Planck mass 2.435×10²⁷ eV and $\rho_c=3\bar M_P^2 H_*^2$, the [outward arithmetic](wall.log) gives 253.22–272.99 over the six scored rows. Each reduced Planck four-volume therefore needs thinning probability about 1.251×10⁻²⁴¹ per channel. Independent channels follow by disjoint Poisson marking with the remainder inert. Equivalently the nucleation saddle supplies that dilute intensity **if** the tensions take these values. The design fixes the rate, then infers the tension. Neither mark counting nor the earlier bicubic computes those tensions. A thinned Poisson process is statistically indistinguishable from continuum nucleation at this level.

**VERIFIED scattering limit.** Continuity of χ and $Z\partial_n\chi$ gives reflection probability $\mathcal R=[(Z_+-Z_-)/(Z_++Z_-)]^2=\tanh^2(\kappa/2)$ for free waves in the rest frame. The transmitted energy fraction is $4Z_+Z_-/(Z_++Z_-)^2$. Each reflected massless particle transfers twice its normal momentum. Two equal, initially isotropic incident baths of energy density ρ on their respective sides transform with Doppler weight $[\gamma(1\mp v\mu)]^{-4}$. Integrating the net pressure gives
$$
P=\mathcal R\rho(1-v^2)^2\int_0^1\mu^2[(1-v\mu)^{-4}-(1+v\mu)^{-4}]d\mu
=\frac{2\mathcal R\rho v(3+v^2)}{3(1-v^2)} .
$$
In the bath frame the deposited energy per area per time is vP. Locally $d(4\pi R^2\sigma\gamma)/dt=4\pi R^2v(\Delta-P)$ ignoring expansion. At large radius P approaches Δ in a stationary bath. The stored wall energy fraction is $R_0\gamma/R$. Negligible wall energy does not guarantee negligible directional stress.

**CONDITIONAL diagnostic after scoring.** [Wall tests](wall.py) use $\rho/\rho_c=10^{-6}a^{-4}$ in the existing reference radiation and reflection 10⁻¹⁸. At present $H_*R_0\gamma<10^{-15}$ and the largest speed deficit among the six rows at onset is about .001142. Perfect reflection instead gives v≈.000854 today at the smallest gap. A warmed bath, finite thickness, thermal nucleation, bubble collisions and the frequency dependence of reflection can all change the result. For example a head-on bath quantum at the strongest one-sector wall has rest-frame energy of order $2\gamma T\sim10^8$ eV today. A sharp impedance step up to this energy requires structure far above the meV gap scale. Strong boosts also slow redistribution of the rare hard particles. No such cutoff, equilibration time or radiation opacity was inferred. The two-reservoir calculation diagnoses drag, while the fluid limit below supposes fast equilibration. Their simultaneous validity remains **UNRESOLVED**.

## An exact check on the fluid limit

**VERIFIED local junction.** For a planar null front moving along +z, upstream radiation at rest of density ρ and negligible integrated surface stress, set $d=\Delta/\rho$. Denote downstream lab energy, flux and normal pressure by E,F,P. Integration of the two conserved fluxes across z−t=0 requires $E-F=\rho+\Delta$ and $F-P=\Delta-\rho/3$. A perfect conformal fluid of rest density r and outgoing velocity u has $E=(4\gamma_u^2-1)r/3,\ F=4r\gamma_u^2u/3,\ P=r/3+uF$. Subtract the two matching conditions and use the first again to obtain
$$
r=\rho+3\Delta,\qquad u=\frac{3d}{2+3d},\qquad E/\rho=1+3d+3d^2.
$$
For equilibrium radiation the downstream-to-upstream entropy flux ratio is $(r/\rho)^{3/4}\gamma_u(1-u)=(1+3d)^{1/4}$. A relativistic compressed layer can store far more energy per local lab volume than Δ. Advection and the trailing profile matter. Only a spatial average with no net boundary flux, or an explicitly homogeneous approximation, justifies the scalar heat ledger.

**REFUTED sufficiency of large N alone.** At b=.69991 the EdS sufficient rms bound first applies at N=2,026,546. Even there u=.341 at a cold present upstream. At N=4096 and the medium amplitude it is .719, despite passing that linear bound. At the smallest b and N=4096 it falls to .002557. A preheated upstream can reduce all these values substantially. [Warm control](wall.log) uses today's numerical mean heat as a fixed input. No actual population of millions of independent fluxes has been constructed. A controlled example needs the charge lattice, wall transparency and transport together.

**CONDITIONAL heat.** The homogeneous radiation law gives $T=(30\rho/(\pi^2g_*))^{1/4}$ and $T\,d(sa^3)=a^3dQ_{\rm heat}$ for deposited proper density in a step. For g*=1 the unheated temperature today is .0001032 eV. With instantaneous equilibrium and the reference ensemble mean added radiation, comoving entropy at today relative to the original bath grows by factors about 2962, 93.84 and 1.305 in decreasing b order. These are entropies at mean energy, upper estimates for a patchy equilibrium gas by concavity. Specular reflection alone is reversible. Particle number after equilibration needs number-changing collisions. For the alternate [JPS channel](jps/README.md), matter heating has the opposite sign to vacuum growth and no entropy functional for the integration constant.
