# One conserved source, three instruments

[Primary protocol](plan.md) · [Mode evaluator](cavity.py) · [Output](cavity.log) · [Lean](Light.lean) · [Order tests](order.log)

## Source and transfer

Treat linearized Einstein gravity in polar areal gauge. Write $ds^2=-(1+2\Phi)dt^2+(1+2H)dr^2+r^2d\Omega^2$. At leading order in G, with radial energy current j positive outwards, impose

$$m'=4\pi r^2\rho,\quad \dot m=-4\pi r^2j,\quad H=Gm/r,\quad
\Phi'=G(m/r^2+4\pi r p).$$

Here m is enclosed energy, distinct from particle mass μ. Local conservation is $\dot\rho+j'+2j/r=0$ and $\dot j+p'+2(p-p_\perp)/r=0$. Thus tidal curvature is

$$K=\Phi''-\ddot H=4\pi G(\rho-p+2p_\perp)-2Gm/r^3.$$

Use a flat Dirichlet annulus from a=1 to b=2. Work in c_light=ℏ=1. The only retained modes are spherical, with $\omega_i^2=k_i^2+\mu^2$, $k_i=i\pi$ and radial waves $\sin(k_i(r-1))/(r\sqrt{4\pi\omega_i})$ for this unit thickness. The real field adds positive and negative frequencies with annihilation and creation operators. The minimal bulk stress has

$$2\rho=\dot\phi^2+\phi'^2+\mu^2\phi^2,\quad
j=-\{\dot\phi,\phi'\}/2,\quad p=\rho-\mu^2\phi^2,\quad p_\perp=p-\phi'^2.$$

Normal order in the cavity vacuum and center the thermal result. At reflecting walls j=0, but p fluctuates. The static support idealization requires tangential surface coefficients $+ap(a)/2$ and $-bp(b)/2$ multiplying radial delta functions to cancel the jumps. We set the inner enclosed perturbation to zero and assume fixed wall masses, arbitrary supporting stresses, no wall displacement and cancellation of any common lapse offset. No claim of a dynamical material realizing those walls. The global mass of the field has vacuum variance zero and thermal variance $\sum_i\omega_i^2 n_i(1+n_i)$, reproduced from volume integrals.

The entire centered stress and detector covariance uses the same ordered bilinear modes. For an instrument X let $B_{ij}^X$ be its symmetric coefficient for signed modes i,j. The connected Wightman function has weights $2w_i w_j B^X_{ij}\bar B^Y_{ij}$ at $\Omega=\omega_i+\omega_j$ in the ordered sum. Here w is $1+n_i$ for positive frequencies and $n_i$ for negative. Scattering and zero lines are retained. The real equal-time covariance uses the symmetric part. No target amplitude is used in the cavity.

## What a pulse misses

A clock at a receives its own reflected pulse from b. Reference time is the unperturbed instant of reflection. Expanding both null legs and converting to proper time at a gives the half-round-trip perturbation at angular frequency Ω,

$$U_b=\int_a^b [H(r)\cos(\Omega(b-r))-\Phi'(r)\sin(\Omega(b-r))/\Omega]\,dr.$$

Take the continuous limit at zero. The second term follows by integrating the lapse difference from a to r before exchanging the integrals. This is gauge independent under a common linear lapse shift. The simultaneous radial ruler on the polar slice gives $\delta L=\int H\,dr$. It assumes synchronized supported stations and independent calibration. It can be collected at the inner wall after signals arrive.

The [curvature coupling](triangle.md) adds terms for $F=:\phi^2:$ proportional to

$$\delta\rho=-F''-2F'/r,\quad \delta j=\dot F',\quad
\delta p=-\ddot F+2F'/r,\quad \delta p_\perp=-\ddot F+F''+F'/r.$$

Both Ward identities hold. The resulting $\delta H,\delta\Phi',\delta K$ divided by $4\pi G\xi$ are $-rF'$, $F'-r\ddot F$ and $F''-\ddot F$. The half-trip integrand becomes the negative radial derivative of

$$[r\cos(\Omega(b-r))+\sin(\Omega(b-r))/\Omega]F(r).$$

F and F′ vanish at the Dirichlet walls in the regulated model. Consequently **the entire wall timing change due to ξ vanishes mode by mode**. The ruler changes by $4\pi G\xi\int F\,dr$. Moving the reflector to an interior supported radius d instead leaves the endpoint term $-4\pi G\xi d F(d)$ for a noninvasive test reflector. Lean checks the response algebra, product-rule substitution and a finite telescoping analogue. It does not prove the differential equations from the action.

| Vacuum, μ=0, 64 modes | Wall echo | Ruler | Reflector at 1.5 | K at 1.37 |
|---|---:|---:|---:|---:|
| Minimal | .00674465 | .00855592 | .00345810 | .623932 |
| ξ=1/6 | .00674465 | .00600873 | .01643336 | .431025 |

Numbers are filtered RMS per G in the specified cavity units. The causal six-stage exponential response is $(1-i\Omega\tau)^{-6}$ with τ=.12 and stationary past. Largest fractional change from 32 to 64 modes was below 2×10⁻⁹ on these RMS observables across both masses and temperatures. At 32 modes the two thermal covariance samples passed the 5 SE criterion for 8192 draws. This is numerical convergence in a radial sector. It leaves out higher angular modes and state-dependent backreaction.

**Causality audit.** Each segment uses the inner enclosed mass and the intervening density or, equivalently, the earlier enclosed mass and flux history. The times contributing to the return are inside the receiver's cone to first order. This uses compatible past data. A global state selection is not a retarded preparation. A spectral cutoff also violates exact microcausality. At the tested spacelike pair the rescaled commutator changes from −.0241 at eight modes to −.000471 at 256. Neither the reduction nor the cutoff is a proof of exact quantum locality. A second independent rival supplied by audit329 uses $H=\Phi=h$ vanishing at the endpoints with $h\propto s^4(1-s)^4$. It preserves radial light times and shifts the ruler by the amplitude times 1/630. Its required anisotropic source need not be a free scalar.

**Operational noise.** Deterministic mean gravity gives no connected induced noise in this approximation. A real stationary Gaussian model can match every symmetrized linear covariance. Instead couple a weak two-state detector to K, using a Hann window of duration 2 or 8 and gap twice the lowest mode. Sum signed spectra before taking the excitation to decay ratio. At μ=2, ξ=0 and duration 8 it gives 5.67×10⁻⁹ in vacuum and .00258561 at β=.8. Classical prescribed symmetric noise gives one. Dissipation, detector reaction or direct matter coupling can mimic the quantum asymmetry. The signal is a weak-response calculation, without an absolute sensitivity forecast. See [finite switching](https://arxiv.org/abs/1511.00701).

## Duration and length tested independently

[order.py](order.py) uses a separate exact conformal control, $ds^2=g(s)^2ds^2_{\rm flat}$ with $g=1+.002(16s^2(1-s)^2)$ for s=r−1. This preserves null cones and the endpoint light time exactly. Maxwell's four-dimensional source-free constitutive tensor is unchanged in this conformal frame. A central fixed clock reads 1.002, a radial ruler 1.00106667, the normalized four-volume 1.0041891. A radial particle with energy twice rest mass takes 1.15511173 vs 1.15470054. This uses a fixed rest standard.

512 synthetic orders per configuration sample independent tick, volume and shuffled rod multiplicities. At 256 radial gaps, raising rate from 4000 to 64000 reduces the perturbed length SE from .000711 to .000179. At fixed total count simply refining the partition does not have that effect. All means passed the frozen tolerance and no marked gap was empty. Halving the one-dimensional rates and dividing the volume rate by 16 compensates a global doubling of scale. Bare order cannot supply an absolute clock or ruler. A fundamental metric generating these same records remains allowed.
