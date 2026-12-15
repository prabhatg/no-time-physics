# Does interplane hopping lock charge to light?

**No dynamical locking at the tested scales.** Adding a normal Wilson hop gives genuinely three-dimensional dispersion. Protecting the three equivalent tangential coordinates already makes the two photon polarizations degenerate at leading derivative order. Charge can still have a different normal speed. A fourth coordinate symmetry removes that particular freedom. At finite mass even the free pole measures a slightly different quantity.

This independent challenge uses the parent action around flat infinite space. [Design](design.md) preceded scoring. [Wilson integral](numbers.log) · [matrix, flow and pole checks](cross.log) · [Lean](Hop.lean) · [Z3](guards.py). The final free C* momenta and covariant gauge sensitivity are additional controls. Run `bash replay.sh` with GNU C++17, Lean 4.19 and the parent Python environment.

## From sheets to a bulk band

Write z for the normal direction (the parent's x) and a,b for the three other Euclidean directions including time. Set w=(1,1,1,h). On each positive link take the transported nearest-neighbor difference with Wilson parameter one. The free symbol and normal contribution in position space are

$$
D(p)=m+\sum_j w_j(1-\cos p_j+i\gamma_j\sin p_j),\qquad
D_z\psi_n=h\left[\psi_n-\frac{1-\gamma_z}{2}U_n\psi_{n+1}
-\frac{1+\gamma_z}{2}U^\dagger_{n-1}\psi_{n-1}\right].
$$

U here is the physical unit-charge transporter, the square of the parent's half-unit link. For sheets H links apart use the ordered product along the path, replacing p_z by Hp_z, so the normal tree coefficient is Hh. Below we take H=1. The h=0 stack has no normal current. At h>0 and m=0 there is one light Dirac point and the normal zone edge has gap ln(1+2h). A continuum bulk expansion requires energies well below that gap and momenta small compared with inverse spacing. At m=.1 the rest gap is ln(1.1) and the normal bandwidth is ln(1+2h/1.1). For h=.01 the bandwidth is only .01802. A massless 3D flow extending down to the mass is then inappropriate. Sending h to zero at fixed resolution is different from first resolving the low-energy band at a fixed positive h.

For normal k let R=1+m+h(1−cos k). The free Euclidean pole satisfies 2R cosh E=1+R²+h²sin²k. With E₀=ln(1+m) its squared rest-subtracted slope is E₀[h²+h sinh(E₀)]/[(1+m)sinh(E₀)]. At m=0 this tends to h². At h=1, m=.1, the slope is .997177 against photon 1. At the three C* test momenta the infinite-time free pole ratios are .89042, .76978 and .66395. They use the pole energy and a mass subtraction, without thermal images or dressing weights. A ratio close to unity at a single lattice momentum could mislead. In particular h=1.2 gives 1.0326 at the first momentum despite a small-k value 1.1879.

## Two polarizations, one directional ambiguity

At leading order retain reflection symmetry and tangential permutations. Use A/2 on each tangential squared curl, B/2 on each mixed squared curl. Put c²=B/A and G=4π√(AB). The ordinary photon obeys ω²=k∥²+c²k_z². In temporal gauge the in-plane 2×2 determinant is

$$
(A\omega^2-B k_z^2)B(\omega^2-k_\parallel^2)-B^2 k_\parallel^2 k_z^2
=AB\omega^2(\omega^2-k_\parallel^2-c^2 k_z^2).
$$

After the gauge zero, the second polarization has the same dispersion. At this order the Maxwell action is metric under normal rescaling. The static potential magnitude is 1/[G√(ρ²+z²/c²)]. Thus all parallel speeds and parallel static work can agree with c=1 even for c=1/2, by taking A twice and B half the isotropic coefficient. Normal work or a tilted ray breaks that degeneracy. This is a rival with reduced symmetry. Four-axis permutation and reflection symmetry in the action and state excludes it. The fermion symbol is allowed an independent coefficient v in front of iγ_z p_z until that last permutation is used. A nonzero temperature, normal seam or different representation can spoil the premises.

## Backreaction on the Wilson regulator

Use physical-link angles. The reference Hessian K=1/[cosh(8 asinh(.10652/2))−1]=10.86184768 equals the half-link Hessian divided by four with the parent's modified face parameter. Higher interactions are different. Our background-field calculation retains only the Maxwell kernel for internal photons and one dynamical Wilson loop. Pure-face self-interactions at isotropic hopping renormalize the common Maxwell normalization. They cannot produce a directional difference at this order. Higher corrections need not be small for the logarithmic face action. The second column set in numbers.log substitutes K=54.93/(4π) to show sensitivity, borrowing a measured normalization from another box. It is not a separately matched bare action.

Define the five-vector P=(M,w sin q), M=m+Σw(1−cos q), d=P², and V_j=∂P/∂q_j. Use the same letters for the scalar-plus-iγ symbols. Let S=D⁻¹. With a transverse external field j varying along i, the second derivative of −log det D has a two-vertex trace tr[S(q+k)V_j S(q)V_j] plus the local seagull −tr[S∂ⱼV_j]. At k=0 the integral vanishes by periodic integration by parts. Its k² coefficient is

$$
-\tfrac12\int \mathrm{tr}(S V_i S V_j S V_i S V_j)
=\int\left[\frac{2w_i^2w_j^2}{d^2}
-4\frac{(2(P\cdot V_i)(P\cdot V_j)-dV_i\cdot V_j)^2}{d^4}\right].
$$

Integrals are over the full Brillouin zone with measure d⁴q/(2π)⁴. The result follows from S Vᵢ S being the conjugate symbol for [2(P·Vᵢ)P−dVᵢ]/d². Use i,j=0,1 for A₁ and 0,z for B₁. The Wilson determinant includes the cutoff bands. A₁=B₁=.0422909034 at h=1 reproduces the earlier Hessian. At h=0 the tangential .43064629 is finite for this mass and B₁ vanishes.

For the charge use the inverse of the averaged fermion propagator in Feynman gauge. Its correction is the contraction of ½∂ⱼVⱼ(p)δᵢⱼ−Vᵢ(p+q/2)S(p+q)Vⱼ(p+q/2) with the photon propagator. The tadpole contributes the same relative kinetic correction to every axis. Define yⱼ=cos qⱼ, fⱼ=M+wⱼyⱼ, L=Σw², Q²=Σ4 sin²(q/2). Project the derivative in pⱼ onto iγⱼwⱼ. Removing the common tadpole leaves the integral Zⱼ of

$$
\frac{1}{Q^2d}\left[\frac{2w_j f_j(1-y_j^2)[w_j(f_j+w_j)-L]}{d}
-2w_j f_j y_j-w_j^2(y_j-1)+L y_j\right].
$$

At h=0 a divided normal coefficient means the right limit. The physical normal derivative vanishes there. The linearized results are c=1+(B₁−A₁)/(2K), v=h[1+(Z_z−Z₀)/K]. The ratio is also expanded only to first order.

| h at m=.1 | A₁ | B₁ | Z_z−Z₀ | c | v | v/c |
|---|---:|---:|---:|---:|---:|---:|
| .01 | .38527 | .000048 | .12041 | .98227 | .01011 | .01029 |
| .2 | .13846 | .00651 | .09460 | .99393 | .20174 | .20296 |
| .8 | .05062 | .03327 | .02030 | .99920 | .80150 | .80213 |
| 1 | .04229 | .04229 | 0 | 1 | 1 | 1 |
| 1.2 | .03641 | .05132 | −.01885 | 1.00069 | 1.19792 | 1.19709 |

**Gauge sensitivity matters.** In covariant gauge the added propagator is (ξ−1) QᵢQⱼ/(K Q⁴) with Qᵢ=2 sin(qᵢ/2). The Ward contraction gives D(p+q)−D(p). After combining the tadpole and averaging opposite q, the numerator reduces to D(p)−D(p)S(p+q)D(p). In the relative kinetic difference the residual comes from −m²∂S. Hence add (ξ−1) times the difference of integrals of m²[yⱼ−2wⱼ fⱼ(1−yⱼ²)/d]/(Q⁴d) to Z_z−Z₀. Form the difference before integrating. At h=.8 this adds .000836(ξ−1). The off-shell derivative at positive m is gauge dependent. None of these coefficients is a measurement of the charged pole. The fully massless interacting Wilson theory would additionally require specifying the critical mass because the Wilson term permits an additive shift.

[Independent matrices](cross.py) check Ward contractions, trace reduction and numerical derivatives for both gauges on 80 momenta. The tensor Gauss rule integrates [0,π]⁴ by evenness at orders 20,32,48,64. The last changes across all cases are below 1.4×10⁻⁸ for both photon coefficients, 1.3×10⁻⁵ for the wave difference and 3.5×10⁻⁶ for its longitudinal change. Convergence differences are diagnostics. They exclude systematics from omitted diagrams and finite matching.

## Massless continuum test

Now assume a massless bulk Dirac mode below the normal bandwidth, matched to v,c,G. This is a separate calculation. Leading logarithms follow from the same two diagrams. Rescale the normal momentum by v in the current loop, yielding A′=1/(6π²v) and B′=v/(6π²) per ℓ=ln(Λ/μ) as in the [prior bulk analysis](../../LAW-0183/bulk/README.md) with the distinguished coordinate exchanged. In the photon frame write r=v/c. For u the normal projection on a four-dimensional unit sphere and d=1+(r²−1)u², J=⟨1/d⟩=2/(1+r), H=⟨(1−u²)/d²⟩=J+rJ′(r)/2. Contracting the Dirac vertices (γ_a,rγ_z) gives a tangential projection −(1+r²)(J−2H/3) and normal projection (r²−3)(2H−J). Their difference divided by 2πG gives (ln v)′. Thus

$$
G'=\frac{r+1/r}{3\pi},\quad (\ln c)'=\frac{r-1/r}{3\pi G},\quad
r'=\frac{(1-r)(3r^3+9r^2+11r+1)}{3\pi G(1+r)^2}.
$$

Inversion r→1/r, c→1/c maps this exactly to the time-distinguished LAW-0183 bulk equations at fixed G. The sign attracts. On .8≤r≤1.2, minus the log derivative of |1−r| with respect to G on logarithmic axes lies between 2 and 4. Thus from a .2 split a residual ≥.0125 persists while α=1/G retains half its value. For infinite massless running equality is approached as α vanishes. No finite flow erases an initial split in this model.

At G=54.93, c=1, r=.8 or 1.2 a decade gives .80463 and 1.19418, and reaching 1% requires ℓ=474.32 or 421.03. At G=137.036 the costs become 1183.31 or 1050.35. These ideal logs extrapolate beyond the lattice test. Strong corrections, instability of faster charges and a true medium mode require separate physics.

**Checks and limits.** Lean checks seven polynomial implications including the polarization determinant after division by B, the projected exchange, duality and rest substitution. Z3 checks signs, bounds, a calibration rival and enlarged coefficient intervals. Neither verifies path integrals. Thermal period, lattice units and the distinguished normal are supplied. The running scale has no clock interpretation. The exercise derives neither duration nor length, and a fundamental metric remains allowed.
