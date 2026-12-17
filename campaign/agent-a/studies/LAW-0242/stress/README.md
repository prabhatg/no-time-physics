# Does binding erase the scalar vertex?

[Design](design.md) · [Compliance rival](rival.md) · [Moment rival](moment.md) · [Numerical and exact tests](rod.py) · [Output](rod.log) · [Lean](Stress.lean)

**Binding produces a finite on-shell response to an oscillating, spatially uniform scalar.** It cancels a spurious response of proper strain to a constant conformal factor. Knowing both integrated spectral budgets does not determine even the first resonant line.

I received the parent's trace-virial proposal, then independently constructed a free elastic line. I saw the parent spectral test after the initial calculations and added the two-moment comparison separately. No material data or measured line are assumed.

## Thin material line

Let X label unstrained position, u(X,t) displacement along the line, γ=exp(2a)η with a=−σ/(√6 M), signature −+++. Ignore gravitational backreaction and transverse modes. Integrate over the transverse coordinates. With ρ(X) rest energy per material length and K(X)>0 the longitudinal stiffness, take each element's action as minus its proper time times [ρ+K(stretch−1)²/2] dX. Stretch is the proper separation of neighbouring labels projected into the element's rest frame per dX. To first order it is 1+u′+a. To quadratic order the relevant Lagrangian per dX is

    ρ u̇²/2 − ρ[1+a+u ∂X a+a²/2] − K(u′+a)²/2.

At a=0 set u=Q f, −(K f′)′=Ω²ρf and K f′=0 at both free ends. To linear order the changing stress, including the boundary distribution, is

    δT⁰⁰=−Q ∂x(ρf 1_line),    δT⁰ˣ=Q̇ ρ f 1_line,
    δTˣˣ=−Q K f′ 1_line.

Both conservation laws hold in distributions. The undeformed density also contributes the ordinary diagonal monopole. Omitting the edge term in δT⁰⁰ or ignoring the binding stress violates conservation. The constant translation mode has no internal vertex. A free body under a static homogeneous a takes u′=−a, so there is no change of proper strain. Dropping the quadratic K a²/2 term would leave a false relaxed elastic energy −K a²/2. The redshift of rest energy expressed in a different time unit remains.

For the Fourier component exp(−iΩt+ipx), p the projection on the line, conservation gives Ω²δT⁰⁰=p²δTˣˣ in Fourier space. With q₀₁=1/√(2Ω∫ρ f² dX), the transition vertex up to a phase is

    T₀₁(p) = −q₀₁ (1−p²/Ω²) ∫ K f′ exp(−ipX) dX.

An independent check in proper detector coordinates uses the linear tidal field R₀ₓ₀ₓ=∂x²a−∂t²a. On the line one can set the spatial metric to unity and remove the shift to this order. The relative acceleration of a freely moving element is −∫₀ˣ R₀ₓ₀ₓ(y)dy, up to the common origin acceleration. Project on ρ f, integrate by parts with the free mode equation and recover the same vertex. At p=0 this uses ∫K f′=Ω²∫ρ X f. A static rescaling has no tidal curvature. A finite Ω homogeneous drive is a different experiment.

## Uniform check and release

For constant ρ,K set v²=K/ρ<1, f=sin(πX/L) on [−L/2,L/2], Ω=πv/L. With rest energy U=ρL one gets

    T₀₁(p)=−(2v/π)√(UΩ) (1−p²/Ω²) cos(pL/2)/(1−p²L²/π²).

For the first even nontranslation mode the strain is odd and the zero-momentum vertex vanishes. For equal endpoint displacement δL=2Q the uniform fundamental coefficient per δL is U L Ω²/π². Compared with a spring carrying its mass entirely on two equal endpoints the ratio is 4/π² for fixed displacement or 4√2/π² for the quantum matrix element because the corresponding modal inertias are U/8 and U/4. The two idealizations use different mass profiles.

Reciprocity for a single canonically normalized scalar with coupling 1/(√6 M) gives the leading spontaneous rate in vacuum

    Γ = k ⟨|T₀₁(k cos θ)|²⟩/(12πM²),      k=√(Ω²−m²).

This uses 2π times the energy shell integral with state measure d³k/[(2π)³2ω]. Finite nonrelativistic recoil shifts the root to Ω=ω+k²/(2U) and multiplies the rate by 1/(1+ω/U) at that root. The log varies only this phase-space factor and vertex argument. True recoil corrections to stresses are not calculated. At exact threshold the infinite-time vacuum rate is zero in three dimensions although the vertex remains finite. A driven coherent mode and a continuum vacuum decay have different preparations. Unknown uniform drive phase can cancel the mean amplitude while leaving a quadratic response. The rate alone supplies no delivery or readout model.

For U=10²⁴ eV, v=10⁻⁵, Ω=.020 eV, m=.99Ω, M=2.435×10²⁷ eV, Γ≈1.01×10⁻⁴⁷ eV. The phase-space correction is about −2.97×10⁻²⁶. The printed rate uses mpmath for the tiny correction after double precision rounded it to zero. The U=10⁹ eV, v=10⁻⁵ example has maximum zero-point strain √(Ω/U)/v≈.45. It fails a small-strain interpretation and remains a formal stress test. No continuum validity claim is made for these illustrative rods.

## What a calibration misses

Use z=πX/L. Set ρ/ρ₀=1+Σ c_j cos(2jz) and K/(ρ₀v²)=1+Σ c_j A_j(z) with j≥2 and

    A_j(z)=[cos((2j+1)z)/(2j+1)−cos((2j−1)z)/(2j−1)]/(2 cos z).

The numerator divided by two is ∫_z^(π/2) sin y cos(2jy)dy. By symmetry |A_j|≤1 including endpoint limits. For Σ|c_j|<.55 both profiles stay positive and the local speed remains below unity at either design velocity. The same first sine mode still solves the equation by differentiation. Its single internal node makes it the first excited mode. Orthogonality preserves total mass and ∫ρf². The k=0 amplitude ratio becomes

    1+Σ c_j (−1)^j [(2j−1)⁻²+(2j+1)⁻²]/2.

* **Matched static compliance.** With c₂=.15 one choice of c₃ between .223971047672 and .223971047673 keeps ∫dX/K fixed. The amplitude increases by .45685%. Opposite signs of the compliance errors at the endpoints are certified using the constant Laurent coefficient of the 48th order geometric expansion of 1/(1+Σc_j A_j), with absolute remainder ≤r⁴⁹/(1−r), r=Σ|c_j|. Continuity ensures existence. The log retains two smaller cases.
* **Matched integrated strengths.** Instead choose (c₂,c₃,c₄)=(77/1438,171/719,150/719). This vector is orthogonal to both mean A_j=(−1)^j 2j/(4j²−1) and mean z²cos(2jz)=(−1)^j/(2j²). The linear line budgets B=∫K and I=∫ρX² are identical to the uniform case. Yet the first vertex ratio is exactly 1359289/1358910. This construction releases static compliance. At fixed length, matching both ∫K and ∫1/K of a uniform line would force K constant by Cauchy.

Either rival can be tested using the mass moment ∫ρ X f or the measured spatial Fourier response. The action uses metric proper time, length, a rest frame, material profiles and a supplied modal normalization. Neither duration nor separation follows from order alone. A metric reproducing the records is allowed.

**Verification.** Run **bash replay.sh** with the parent dependencies, optionally **--skip-lean**. Lean checks five reduced real implications. Z3 checks four incompatible systems and two control systems. SymPy verifies the two initial mode identities. Rational arithmetic checks both matched designs. Time integration, quantization, the physical continuum and the action reduction remain assumptions or analytic arguments. The angular quadrature checks use 10⁻¹⁰ absolute error in leading-amplitude units. Printed rate comparisons use 10⁻⁷ relative tolerance and the dimensionless amplitude table also allows 10⁻¹² absolute drift.
