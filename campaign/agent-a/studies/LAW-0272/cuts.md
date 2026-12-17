# A dynamical test of a static match

[Mass matrices](matrix.md) · [Lean](Match.lean) · [Arithmetic and numerical checks](spectrum.py) · [Results](spectrum.log)

## What is forced at one scale?

Restrict the neutral scalar block to a scalar-number-conserving homogeneous renormalizable pencil. Use A=m²z, C=n²z and t=u². Its doublet block is A I+tB with B Hermitian. Its last diagonal is C+ct and its transition vector is √(zt) v up to a common phase. Assume equality of all three eigenvalues as multisets for every z,t. At z=0 the eigenvalues of B together with c must be {1,1,0}. If c=0, B=I and A+t is always an eigenvalue. The matched determinant at A+t is (m+n)²zt² for z,t positive, a contradiction. If c=1, diagonalize B to (1,0). With x,y the two squared transition magnitudes the determinant of K−λI is

    (A+t−λ)(A−λ)(C+t−λ) − zt[(A−λ)x+(A+t−λ)y].

At λ=A and A+t the two polynomial equalities force y=0, x=(m+n)². Lean checks the nonzero factor (up to sign) and the last implication. Z3 checks the same cases. The classification assumes the pencil form. A constant basis orientation is still invisible to these eigenvalues. In particular an arbitrary neutral rotation need not preserve the weak current. Charged-block and gauge-completion constraints must be imposed separately. A diagonal-only prescription misses the transition term.

## Pair cut with a physical sign

Work at a point in the broken phase. Take a constant Takagi basis with nonnegative masses mᵢ. For a canonical real perturbation r define G=f∂ᵣ M in that fixed basis. Then f∂ᵣK has entries mᵢGᵢⱼ+mⱼGᵢⱼ*. For each **ordered** pair, set Gᵢⱼ=a+ib. With the convention for a positive absorptive part, take

$$
 \beta=\sqrt{[1-(m_i+m_j)^2/s][1-(m_i-m_j)^2/s]}
$$

above threshold and zero otherwise. In units β/(16πf²) the Majorana cut and complex-scalar cut respectively give

$$
 [s-(m_i+m_j)^2]a^2+[s-(m_i-m_j)^2]b^2,
 \qquad (m_i+m_j)^2a^2+(m_i-m_j)^2b^2.
$$

Use canonical free propagators and the two-particle optical sum. The scalar and pseudoscalar spin traces are twice the two brackets, from 4(pᵢ·pⱼ∓mᵢmⱼ). A half in the ordered Majorana sum removes double counting, including the identical-state symmetry factor. The complex scalar and its antiparticle are distinct. The integrated two-body phase volume is β/(8π), with the optical factor 1/2. For conventions see [Dreiner, Haber and Martin](https://arxiv.org/abs/0812.1594). These free-cut and field-theory steps are analytic inputs to the formal proof.

**Consequently** for two perturbations r,d the projected observable is

$$
 W_{rd}(s)=\frac{16π f^2}{s}\operatorname{Abs}\Pi_{rd}(s)
 =\sum_{i,j}\beta_{ij}\Re(G^r_{ij}G^{d*}_{ij}).
$$

The Lean statements response, positive and oddEven establish the polarized algebra, positivity of each excited diagonal numerator and the orthogonal control. Threshold and phase-space factors are external. This is a positive Gram matrix. A source is blind exactly when it has zero derivative on every open pair. Below the light–heavy threshold, variation of the heavy eigenvalue alone is invisible. At asymptotically high s the norm approaches the Frobenius norm of each mass derivative, formally extrapolating the tree vertices. In the CP-aligned example W for radial and angular directions is diagonal and tends to (4m²+n²)I. No relative minus sign from vacuum statistics survives in an inclusive probability.

At √s=n only the light levels contribute. Set D=n−m+2δ and tₛ=δ/D. Their light diagonal derivatives are m(1−tₛ)±ntₛ, with an extra i for the angular source. B and the two charged degrees give 3m²β(m,m) equally. Thus

$$
 W_{σσ}-W_{aa}=4mn\frac{u^2}{D^2}\beta(m-δ,m-δ)
 =12.00832945\ {\rm GeV}^2.
$$

Arb gives Wσσ=4,695,121.978 GeV², a relative difference of 2.55762 ppm. At H=0 the difference is zero. The radial width into this block is 3.70378×10⁻¹⁰ GeV at the trial mass. The angular value uses a **virtual source at the same invariant mass**. The light axion cannot access these states. These are restricted cuts, without other final states, thermal corrections or measured pole residues. The charged radiative gap used for tracks is not inserted in the tree identity. Electroweak corrections and source normalization can exceed the small contrast. There is no established apparatus delivering both calibrated sources.

A low-energy check is the dispersive moment ∫ AbsΠ(s) ds/(πs³). For a diagonal unmixed entry with derivative magnitude m, the integral of β/s² is 1/(6m²). The moment is 1/(96π² f²) per entry or 2.30978×10⁻²¹ GeV⁻² for five at H=0. A local higher-derivative coefficient and omitted UV channels can contaminate its extraction. Numerical quadrature after mixing is in the log. The high-energy and 129-energy-grid tests, plus 200 random complex-background checks, pass the protocol tolerance.

## Rival with all the same masses

Keep the kinetic terms canonical but put K′=UKU† with U=exp[i(z−1)Q], Q=diag(1,1,−1,−1,1) in the original gauge basis. This covariant higher-dimensional interaction preserves every constant-background eigenvalue and is identity at z=1. Its radial derivative acquires 2i[Q,K] in f units. A mere change of variables would also transform the kinetic term and restore the old S-matrix. Here that connection is absent. This example spends a new phase interaction and can break CP. At √s=3n the numerical shifts in Wσσ and Wσa are **39.00738 and 9.75184 GeV²**. At H=0 the commutator vanishes. The high-energy norms still agree. The mixed moment rises from zero by 1.62827×10⁻⁷ in units 1/(16π²f²). An interference experiment would subtract the rates from normalized sum and difference sources. Phase control, source currents and an independent normalization are essential. This is a discrimination criterion within an EFT, with no claim that its high-energy extrapolation is realized.
