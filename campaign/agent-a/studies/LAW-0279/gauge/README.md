# Can a Ward identity predict magnetic stiffness?

**The minimal walk gives zero. A single local gauge-invariant fermion coupling can give either sign while preserving the entire zero-field walk and every one-photon vertex.** For the specified filled sea the static magnetic curvature of the rival is −1.4λ on 4³ sites and −1.32871785984λ in infinite volume at m=.6. These values assume unit link charge.

[Protocol](design.md) · [Lean](Gauge.lean) · [Axioms](Gauge.log) · [Independent matrices and intervals](magnetic.py) · [Results](magnetic.log)

## Link transport and the Ward identity

Use the [parent walk](../plan.md). Let vertex indices include spin and chirality, with equal real phase α on all states at one spacetime site. For the forward edge from y to x use a transport Lₑ=exp(iAₑ). The reverse transport is its conjugate. Let Tⱼ advance along the positive j axis with this phase. The conditional shift is Sⱼ=Tⱼ⊗(1+σⱼ)/2+Tⱼ†⊗(1−σⱼ)/2. The two orthogonal spin subspaces and unitary Tⱼ make the shift unitary. Use W=SₓSᵧS_z on the initial time slice. Left-multiply U by the onsite phase on the temporal edge to the next slice. The reverse shift in W† reverses both path order and link phases.

Under Aₑ→Aₑ+α(head e)−α(tail e), individual paths acquire only the endpoint phases. The result for the whole step is K→D_out K D_in†, D=diag(exp(iα)). Differentiating, with Bᵥₑ=δᵥ,head−δᵥ,tail, gives the lattice Ward identity

    Σₑ Bᵥₑ ∂Kₓᵧ/∂Aₑ = i (δᵥ,x−δᵥ,y) Kₓᵧ .

A static closed kernel element has zero local gauge variation. This condition leaves transverse response undetermined. The eight Lean statements verify the algebra. In particular link starts with the elementary phase derivative, localCoin handles mixing within a site, and add, chain and adjoint propagate the identity through sums, finite matrix products including all intermediate indices, and conjugate reverse paths. Set the endpoint functions to the indicator of v. The complex exponential derivative, analytic identification of the projectors and subsequent response formula are separate mathematical steps.

## Why the minimal filled response vanishes

Count V sites and use exp(−iE) for the eigenvalues. Work with E∈(−π,π) and fill every E<0. On an even box S=(−1)^x τz flips the sign of every supplied conditional-step W because its x shift changes parity. The onsite chirality mixing in the block form of U anticommutes with τz. Hence S U S=−U for arbitrary static spatial phases. This gives pairs E<0 and E+π>0. Neither gap closes for the uniform nonzero mass because each W eigenvalue exp(iφ) gives cos E=n cos φ. The determinant of U is one as the outer W determinants cancel and the coin has unit determinant. The total sum of principal phases is therefore constant along every connected spatial deformation. The negative sum is half the total minus πV. At zero field the total is zero, giving filled energy −π per site independent of static link phases.

This also sets the static quadratic term of the filled-sea effective energy to zero, including explicit second derivatives of the step. For time-dependent minimal probes the logarithmic link vertex iU†∂U commutes with S. Under propagation it still commutes with S. Every such one-body observable has filled expectation half its full trace since S exchanges the two projectors. For a traceless spatial current this gives zero even at nonzero amplitude. The pairedTrace lemma checks the last scalar implication. A temporal phase may give a constant trace background. A neutralizing convention is needed if the probe is made dynamical. The same proof does not set each transition probability to zero.

## A competing walk with identical linear vertices

For each spatial plaquette take the oriented angle Fᵢⱼ(x)=Aᵢ(x)+Aⱼ(x+i)−Aᵢ(x+j)−Aⱼ(x). Put

    B(x)=Σᵢ<ⱼ [1−cos Fᵢⱼ(x)],    Uλ=exp(−iλ B(x) τx) U .

The extra output coin mixes the same site's chiralities and uses the initial slice's local flux. The stencil has finite range. It assumes plaquette information can reach the update, with extra local substeps if needed. It is unitary and gauge covariant. Both B and its first derivative vanish at the zero field. This preserves the free calibration and all linear vertices. But S conjugates the extra coin to its inverse. The negative-energy pairing need no longer apply. The source contains a new dimensionless quadratic fermion–flux contact with tunable λ.

Let A=aA⁰ be a static pattern. Define D=V⁻¹Σₓ,ᵢ<ⱼ(F⁰ᵢⱼ(x))². Use the second derivative of the occupied phase sum per site divided by D, for D>0. This is the dimensionless magnetic stiffness in the convention Δenergy/site=C_B D a²/2. When link phases are ℓ times a physical unit-charge potential and time and space steps coincide, division by ℓ⁴ gives the static magnetic energy density. A pure gradient has D=0 and no shift.

The first derivative of the extra coin is zero, so its only quadratic contribution comes from the free occupied expectation of τx times λ B″. In momentum space define cos E=n w with w=∏cos kⱼ−∏sin kⱼ. Then Γ=(U†−U)/(2i sin E) has eigenvalues ±1, and the occupied projector is (1−Γ)/2. The trace over four components of τx times this projector is −2m/sin E. Summing within the occupied space avoids choosing a basis in a degenerate band. Translation invariance gives

    C_B = −2λ m ⟨(1−n² w²)^(−1/2)⟩ .

A unit linear gauge vertex does not fix this coefficient. On the 4³ grid w²=1 at one quarter of the momenta and zero elsewhere. The resulting factor 1.4 is exact. With identical copies contributions multiply by their number. The curvature is the static one-loop contact in this external field convention. There is no electric contact in this deformation, hence no evidence here for a complete Lorentz-invariant Maxwell term. Choosing λ to fit a magnetic measurement would spend a new parameter.

## Quantitative challenge

For the infinite-volume Arb calculation expand the integrand with coefficients binom(2j,j)n^(2j)/4ʲ. Average w^(2j) over the full cubic Brillouin zone. Only even powers survive. The term with 2i sine factors per axis has multiplier binom(2j,2i) and the cube of (2i)!(2j−2i)!/[4ʲ i!(j−i)! j!]. Since |w|≤1, the positive tail from j=100 is bounded by n²⁰⁰/(1−n²). The absolute curvature at |λ|=1 is enclosed within 4×10⁻¹⁷ of 1.3287178598416073. Separate box calculations at 8, 16 and 32 sites per axis approach that value.

The independent 256-dimensional matrix reconstruction uses static x-links cos(πy/2), one perturbed link and a pure gradient. It checks finite covariance under an additional gauge transformation, norm preservation, the unbroken and broken grading and the quasienergy gaps. Numerical differences extrapolated from amplitudes .001 and .002 agree with the signed prediction to 10⁻⁶ for both nontrivial patterns, for λ=0 and ±1. Three UNSAT and one SAT checks in Z3 cover the reduced sign, pairing and free-contact alternatives. A sign change with arbitrary backgrounds is not inferred from those finite tests. Run bash replay.sh or bash replay.sh --skip-lean.
