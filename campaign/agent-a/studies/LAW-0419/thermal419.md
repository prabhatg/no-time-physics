# Independent audit of a thermal completion

This supplementary calculation starts from the LAW-0418 weights and a proposed equilibrium displacement model. It uses no other evaluator. [Code](thermal419.py) and [output](thermal419.log) are predictions and counterexamples. The bath temperature, oscillator realisation and assignment of optical or atomic controls to displacements are assumptions.

## A sign change at strictly separated gates

Let T be the gate, sT the separation of starts, x the bath angular frequency times T, and θ the product of T and the bath temperature in units of ℏ/kB. Write d for either the original logarithm or the long-minus-two-short contrast, optionally convolved with a nonnegative unit-mass gate h supported in [0, ε]. Let B be the Fourier transform of d and K = A tP T ω₁ω₂ Q₁₂ where the ω factors belong to the probes. With a positive sine convention for the delayed displacement, assume

$$
 R/K=(2/\pi)\int_0^\infty |B(x)|^2\tanh[x/(2\theta)]\sin(sx)\,dx .
$$

This follows from R twice the imaginary displacement overlap and the thermal symmetric covariance having weight coth. At s>1+ε, the symmetric covariance at this lag vanishes by disjoint support, yet the response has the form

$$
 R/K=\iint d(u)d(v)\,2\theta\,\mathrm{csch}[\pi\theta(s+u-v)]\,du\,dv.
$$

For a positive argument b, the Abel-regularized sine integral of tanh[x/(2θ)] is πθ csch(πθb). One can integrate by parts using the cosine transform of the derivative, or expand the decaying correction to 1. The strictly positive gap keeps this regularization uniform. At zero temperature replace the kernel by 2/(πb).

Both kernels are positive mixtures of decaying exponentials. At nonzero temperature use the positive odd exponential series of csch. At zero temperature integrate exp(−zb) over positive z. For each z, the whole weight has positive Laplace transforms of either sign. The contrast has zero integral and changes sign once, positive before the reset p and negative after it. Subtract the value at p of each exponential before integrating. It follows that the increasing exponential has negative weighted integral and the decreasing one positive. Smoothing multiplies this pair by two positive factors. Consequently **the unsplit response is positive and the matched contrast response strictly negative** at all these separations, at any finite temperature, for every interior p. This requires that the *source* also implement the contrast, e.g. through an intervention comparing two preparation settings. Subtracting already measured readouts alone does not change the bath.

In vacuum the large-s leading terms are 2/(πs) and −p²(1−p)²/(πs³). The contrast has first moment −p(1−p)/2 and zero mass, unchanged by the smoothing. At positive θ the leading decay is exponential in πθs. These statements assume a fixed gate. An abrupt frequency cutoff at x=8 reverses the midpoint contrast sign at s=2 in vacuum. This rival changes the full symmetric spectrum and generally its disjoint-lag covariance.

The script checks the unsmoothed vacuum Laplace integral against an expansion using exact rational moments through degree 160. Both unsmoothed absolute masses are at most one at p=1/2. The neglected even terms contribute at most 2/[πs^163(1−1/s²)]. The numerical smoothed vacuum integral stops at z=300. Its tail is bounded by 2 exp(−300a)/(πa), where a=s−1−ε≥.2. Finite temperature sums use a geometric tail majorant with the same gap. Floating quadrature is a numerical check.

## Work and ultraviolet sensitivity

For a conditional displacement from thermal equilibrium, set Kₐ = A tP T ωₐ² Qₐₐ. Its mean added oscillator energy W satisfies

$$
 WT/(\hbar K_a)=\pi^{-1}\int_0^\infty x |B(x)|^2\tanh[x/(2\theta)]\,dx.
$$

It is recoverable by the inverse displacement in the ideal model. The whole and midpoint contrast both give leading divergence log³ X/(3π) up to angular cutoff X. Indeed the unsplit large-x transform multiplied by x is π/2−i(log x+γ) plus an error at most 2/x by integration by parts. For the midpoint contrast the leading log cancels at the first boundary and reappears at the reset. A thermal factor approaches unity there. A box smoother on [0, ε] multiplies power by sinc²(xε/2) with sinc y = sin y/y. Before smoothing both transforms satisfy x|B| ≤ log x + 3 + 10/x for x≥2, using the cancellation between the whole and first half. Thus the smoothed energy tail beyond X is at most

$$
 \frac{4}{\pi\epsilon^2 X^2}(L^2/2+L/2+1/4),\qquad L=\log X+3+10/X .
$$

The two Gauss rules agree within 10⁻⁹ before adding this tail. For matched gates the inequality |sin(sx)|≤sx also implies W ≥ ℏ |R| Kₐ/(2sT |K|) for K nonzero. The formal zero-lag slope of the displacement overlap gives equality in the infinitesimal-lag limit with finite energy. A retarded sequence involving overlapping gates need not implement that overlap.

## A lower bound from equally spaced records

Here the full transfer can be unknown. Suppose V>0 is the source phase variance, and its **even** symmetric spectral measure divided by V is the probability law of the signed angular frequency Ω. This spectrum must describe the same displacement, excluding any independent readout noise. At known bath temperature the energy is

$$
 W/V=\hbar\,\mathbb E[|\Omega|\tanh(\hbar|\Omega|/(2k_B T_{bath}))].
$$

If the symmetric correlations at every positive integer multiple of spacing L are zero, ΩL modulo 2π is uniform. All nonconstant Fourier coefficients vanish, and trigonometric polynomials are dense. Folding to [−π,π] can only reduce the nondecreasing energy integrand. With η = kB T_bath L/ℏ,

$$
 \frac{WL}{\hbar V}\ge\frac{1}{\pi}\int_0^\pi y\tanh[y/(2\eta)]\,dy .
$$

The right side tends to π/2 in vacuum and scales as π²/(6η) for large η. A flat symmetric band limited to |Ω|≤π/L attains this lower bound under the discrete constraints alone. Redistributing this band to higher aliases preserves every sampled covariance and can cost arbitrarily more energy. Neither statement requires the folded solution to have compact temporal support. Infinite observations are unnecessary for a weaker bound. In vacuum, use the absolutely convergent cosine series of the absolute wrapped angle and bound each unknown normalized cosine coefficient by one. With measured upper bounds ρₙ on normalized correlations for a finite set J of positive odd lags this gives

$$
 WL/(\hbar V)\ge(4/\pi)\sum_{n\in J}(1-\rho_n)/n^2 .
$$

For example, zero covariance at one spacing gives 4/π by this method. Correlation errors need simultaneous coverage. A free classical record generator with no source-dependent displacement evades this entire thermodynamic argument. A conventional quantum oscillator bank in fundamental spacetime can also implement the exact same spectral measure, displacements, work and response. These tests constrain equilibrium coupling and bandwidth, leaving that competing interpretation intact.
