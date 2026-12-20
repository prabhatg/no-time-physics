# Can a balanced source predict gravity?

Independent physical challenge. The inputs supplied were the mechanical Hamiltonian, the two shift prescriptions, and the [previous calibration](../LAW-0355/variation.md). I used no scores or code from the new mechanical calculation. The question is whether this calibration determines the gravitational response, even granting the measured material force.

## Design recorded before scoring

Keep a fixed measured strain-force difference A per axis and a common temporal envelope f. Use an anchored cubic array with radial profiles W at the origin and at paired offsets along three axes. In flat (+−−−) coordinates with c=1 take a compact stress contrast with zero density and flux in the calibrated load and isotropic pressure A f W. Try three completions.

* Cancel that load at the six offset profiles. Expect identical integrated balance but nonzero local exchange at nonzero frequency.
* Cancel it at the same profile. Add a compact conserved double derivative of a spatial diagonal tensor Y whose ith component is proportional to the sum of the two profiles displaced along i. Compare coefficients −1,0,+1. Predict exact local conservation, equal integrated strain and opposite signs in an oblique gravitational wave. Along a cube axis and the body diagonal expect null results. Co-location of all offsets must also give zero tensor wave.
* Take A and d as the units of energy and length, use L=d, offsets ±d, and regularize the point profiles using a normalized radial polynomial proportional to (1−r²/R²)⁴ within R=d/4. The time profile is (1−t²/T²)⁶ within T=2d. The primary oblique direction is (1,1,0)/√2 with first polarization (1,−1,0)/√2 and second (0,0,1). At frequency ω=1/d expect positive plus strain Fourier amplitude in the convention of positive spatial length change for positive coefficient and A. Check its factorization by direct quadrature and at ωd=.5,2. Use Gauss orders 20 and 32 with absolute difference below 10⁻⁹ on dimensionless results. Check compact discrete identities with a full halo to 10⁻¹¹. Probe spacetime boundaries separately by clipping the halo. This is an analytical ambiguity and a deterministic consistency test. No observational sensitivity or empirical ranking is assumed.

## Why the uniform test is insufficient

With the integration domain of x the entire real line, shift both x arguments of the potential to x+u and change variables to that sum. The stationary partition function and the energy levels are unchanged. In classical Hamiltonian dynamics the instantaneous generalized force derivative is $\partial_u H=-\dot P_x$ for this prescription. Its integral through a finite pulse equals the negative momentum change. A periodic or resting endpoint kills that integral independently of what the internal loop did. A clamped endpoint, a nontranslated boundary, and a local source acting on only one term give different answers. A varying u generates an additional momentum term in the translated Hamiltonian. Mechanical compensation under this uniform variation does not establish a locally conserved stress or identify the lapse response.

For a concrete mapping one could assign the clamped, infinitesimal phase contrast $\delta a(t)$ about π/2 at x=0 a pressure integral per axis
$$
 A f(t)=E_*\,q p'(0)(2/47)\,\delta a(t)/3
$$
using the energy calibration $E_*$ of the determinant. This sign follows from $h=3(e-t_\mathrm{mixed})$ with zero density contrast and $t_\mathrm{mixed}$ equal to minus pressure. In a moving apparatus instead take the actual measured force history, including recoil, as the input. The calibrated cubic strain only fixes the combination of density and pressure. Assigning it all to pressure is an example. No correspondence between the shape coordinate and physical metric variation has been derived. A fixed twist remains a resource, and a changing twist requires the work $\int \partial_\theta H\,d\theta$.

## Compact localized competitors

Write $W_i=[W(\mathbf x-d\hat e_i)+W(\mathbf x+d\hat e_i)]/2$ and $\bar W=\sum_i W_i/3$. The first support prescription yields $T^{ij}=\delta^{ij}A f(W-\bar W)$ and zero other components. The spatial integral vanishes at every t. However the spatial divergence is $A f\nabla(W-\bar W)$ and its mixed curl is generically nonzero. Opposite forces need a physical transport channel even with perfect integral balance.

Next choose co-located opposite pressures and allow a localized response of the support with
$$
 Y^{ij}=\delta^{ij}\,\frac{b A L^2}{3}\,f(t)\,W_i(\mathbf x),\qquad b\in\{-1,0,1\},
$$
with no sum on i in this definition. In coordinates $x^0=ct$ add the **symmetric** contrast
$$
 \Delta T^{00}=\partial_i\partial_jY^{ij},\qquad
 \Delta T^{0i}=-\partial_0\partial_jY^{ij},\qquad
 \Delta T^{ij}=\partial_0^2Y^{ij}.
$$
The first component describes a redistribution of energy whose total vanishes on every slice. The second carries energy and the third balances momentum. Commuting partials gives $\partial_\mu\Delta T^{\mu\nu}=0$ pointwise, and every component integrates to zero over spacetime. This perturbation respects the cube rotations. Its linear coupling $\frac12\int h_{\mu\nu}\Delta T^{\mu\nu}$ integrates by parts to a tidal coupling $-\int Y^{ij}R^{(1)}_{0i0j}$ in the convention $2R^{(1)}_{0i0j}=h_{0j,0i}+h_{0i,0j}-h_{00,ij}-h_{ij,00}$. The linear curvature is zero on flat space with or without a constant coordinate strain. The extra coefficient b is thus invisible to flat apparatus calibration. The same term can be added to *any* initial conserved source with a specified energy history. The predictions below are differences from that source.

## An independent signed measurement

Use [linearized retarded gravity](https://webspace.science.uu.nl/~proko101/JeroenBurgers_gw3.pdf#page=25), a weak source and a far observer. The plus metric strain convention is positive spatial extension along the first polarization p and contraction along the second s. Use the transverse, traceless projection, retaining the full emission-time shift $\mathbf n\cdot\mathbf x/c$ across the source. Define $\tilde h_+$ by Fourier transformation in observer retarded time, $\tilde f(\omega)=\int e^{i\omega t} f(t)dt$ and $\widehat W$ by the spatial transform. In the wave zone,
$$
 \Delta\tilde h_+
 =-\frac{2G b A L^2}{3c^6 r_\mathrm{obs}}\,
 \omega^2\tilde f(\omega)\widehat W(\omega/c)
 \sum_i(p_i^2-s_i^2)\cos(\omega d n_i/c).
$$
Indeed the far Green function contributes $4G/(c^4 r_\mathrm{obs})$, and the plus projection contracts with $(p_i p_j-s_i s_j)/2$. The two time derivatives give $-\omega^2/c^2$. For the oblique direction the sum is $\cos(\omega d/(\sqrt 2 c))-1$. Constant and isotropic contributions cancel. The leading signal scales as $\omega^4\tilde f$ for fixed d. A leading quadrupole approximation would miss it. The signed Fourier measurement requires a phase reference tied to the source. Wave power alone loses the sign.

[Code](physical.py) · [Output](physical.log). The compact finite stencil uses a temporally sampled central load and six shifted copies with offsets two lattice steps. All divergences of the double derivative vanish within tolerance. The untransported separated load gives maximum divergence 1 and mixed curl .75 in stencil units. Truncating the conserved source in time or space gives apparent residuals .125 and .25. The independent continuum test integrates $f''$ directly with shifted arrival phase and compares against the factorization above. At $\omega d/c=1$ the dimensionless plus Fourier amplitudes for b=−1,0,1 are **−.0950689752, 0, +.0950689752** after dividing by $2G A L^2/(c^5 r_\mathrm{obs}d)$. Axis and body diagonal nulls pass. All three alternatives have the same flat mechanical and current history. This result tests an additional curvature coupling at nonzero wavelength, beyond the scalar improvement in [0329](../LAW-0329/README.md).

**Limits.** The compact tensor is a difference of sources. Positivity is not implied for a signed difference. A large stationary common background can dominate the bounded perturbations in the apparatus. No healthy dynamical support action, causal trigger for the six profiles, or microscopic energy budget for their preparation is inferred from the ansatz. Here their correlated time profiles are prescribed, with c, G, orientation, d, R, T and L supplied. The radiated metric travels outside the compact source. At this linear order its own energy and recoil are beyond the retained order. A real outgoing material packet would also carry flux across the integration surface, invalidating the compact test unless that flux is included. A time-of-flight measurement can probe the propagation phase and angular comparison can probe d in wavelength units. A fundamental metric remains entirely compatible. This challenge leaves both the local completion and its tidal response open.
