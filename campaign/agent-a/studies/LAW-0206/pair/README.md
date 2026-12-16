# How much of the fourth-order correction is determined?

**Certified finite comparison.** The two-vector action passes the first-order boost test. Its leading vacuum-polarization correction still leaves a shallow gap error of **1.26% at P=5 and 1.36% at P=6**. The missing fourth-order term can be identified shell by shell. Enforcing it reduces the P=6 error to .13%. That last step uses covariance as an input. Independently, the two-vector decay width reaches **1.16% of the shallow rest gap** under the local source normalization, so a real-pole calculation alone cannot pass both tests.

[Forecast](plan.md) · [Previous singlet reduction](../../LAW-0205/pair/README.md) · [Main results](pair.log) · [Resolution](control.log) · [Self-energy, production and cuts](cuts.log) · [Pauli vertex](pauli.log) · [Cell control](cell.log) · [Lean](Blocks.lean) · [Exact algebra](formal.py)

## One current with two positive modes

**Analytical assumptions.** Use four-dimensional Lorentzian signature (+−−−), c=ℏ=1, unit rest mass and one Dirac current j. The two Stückelberg sectors have canonical kinetic terms, masses μ and 1 and interaction −√(s q) j·(A₁+A₂/4). The bookkeeping variable s counts powers of charge squared. Use q=e²=16π²/z₀=.499698104… from the inherited soft calibration z₀=Σ(S+4D) E₁(x/16)/3=316.018149876…. On spacelike transfer Q the free current kernel divided by q is

    G(Q)=1/(Q+μ²)+1/[16(Q+1)].

Use the same line in every retained loop and tree. The fields have limiting speed one by construction. The neutral source is a local auxiliary pseudoscalar with a separate inverse cost for each mass, one at 1.50 and one at 1.99. Suppress its own virtual loops. Include the filled relativistic vacuum in the covariant Dirac loops, both frequency signs of the pair, and the inherited finite angular projection. This model is not a continuum limit of the order records. The Hamiltonian time, four-metric, momentum labels, quadrature radius, normalization and mass scale are supplied.

For a single mediator of mass a the dimensionally regularized one-loop shift before on-shell mass subtraction and the Pauli coefficient are respectively

    L=t²+(1−t)a²,
    δm_a = q/(16π²) ∫₀¹ [−(2+2t)log L−2t] dt,
    F₂,a(0) = q/(4π²) ∫₀¹ t²(1−t)/L dt.

Add each function at μ and 1 with weights 1 and 1/16. At μ=.5, δm=.004411609 and F₂(0)=.002508493 to the displayed rounding. In the Lorentz-covariant on-shell scheme the shift δm/E(p) cancels against the same scalar insertion at every momentum. Apply a unit-residue field subtraction. The longitudinal current vertex follows from the inverse-propagator difference. The threshold T=√(4+P²) uses the renormalized mass. Convexity of the one-particle energy and the bound ω(k)≥|k| protect the symmetric split against free radiation. No separately fitted moving energies enter. The order-q² one-particle dispersion is renormalized on shell by assumption.

### One-loop production and an actual fourth-order interaction

Use the [subtracted triangle](vertex.py) from LAW-0205 for the complex production amplitude 1+s h on each shell. The code rescales each earlier coefficient by 8q and adds the heavier contribution with relative weight 1/16. Its imaginary part at radial momentum r and energy e_r=√(1+r²) must agree with the elastic continuum cut

    q (2−1/e_r²) e_r r/(4π) ∫₀¹ G(4r²t) dt.

[Separate angular quadrature](cuts.py) checks every radius at 6, 10 and 14 radial nodes, across all four masses. The actual interaction is the [projected singlet](pair.py) with the complete Clifford contraction ρ−J, the two single-leg spacelike virtualities Q₁,Q₂ and their symmetrized propagator. The dimensionless coupling is attractive in the static limit. The projection has finite radius two, angular multiplicities and a boost Jacobian, as in LAW-0205. A real finite matrix cannot by itself generate the continuum cut.

For the unit Dirac field the renormalized transverse polarization in the spacelike screening convention is

    Π(Q)=q/(2π²) ∫₀¹ x(1−x) log[1+Q x(1−x)] dx.
    a=1+4/Q,
    Π(Q)=q/(4π²) [(1−a/3)(√a atanh(1/√a)−1)+1/9].

The tensor in mode space is the outer product of the charge vector times the transverse projector and QΠ. Consequently Dyson expansion adds **Q G(Q)² Π(Q)** to the current kernel at the next order, including the interference of the two propagators. The coefficient vanishes at Q=0. The exact primitive follows by setting u=2x−1 and integrating by parts. [Formal checks](formal.log) verify its rational reduction. Independent Arb quadrature agrees at four transfers. This is the one-Dirac contribution only. No full tower or all-order resummation is inferred.

Use the mean of the two leg evaluations of G in V and of QG²Π in W. The Hamiltonian is H=D+sV+s²W, D the positive free pair energy. The polarization is dynamical, yet contributes no moving trace discrepancy because its same-radius matrix elements obey the same covariance as V. The distinction is important for any proposed alternative propagator. Changing the on-shell scalar function alone in this fourth-order insertion cannot repair a trace defect arising from iteration of the leading interaction.

## Deriving the necessary fourth-order matrix

**Analytical derivation with exact noncommutative checks and Arb coefficients.** Divide the finite space into radial shells. A shell has one value D_r and a block of angular states. For any matrix A use A_d for its block diagonal and A_o for the remainder. Use an orthogonal change O=exp(sK+s²L) with skew K,L vanishing inside each block. Off block, put

    K_ij=V_ij/(D_j−D_i),
    R=W+[V_d,K]+[V_o,K]/2,
    L_ij=R_ij/(D_j−D_i).

Expanding OᵀH O gives D+sV_d+s²R_d through s². In particular R_rr contains the folded contribution Σ_{t≠r} V_rt V_tr/(D_r−D_t). This includes mixing with every other retained radius. Since D is constant on each block, its squared spectrum after removing P² has first- and second-order matrices

    U=2D V_d,              B=V_d²+2D R_d.

All primary shell entries of U and 2D W_d agree at rest and in motion to 10⁻²², including the 30 prior shell labels for P=1,2,3. This covers a stronger condition than the source-weighted double-pole tests. The absolute double-pole coefficients need not vanish. At order s² the trace of B equals tr(V²+2DW). The equality with the directly squared full block is checked independently. At μ=.5 the moving-minus-rest differences are −.002801515 and −.003089568 at P=5 and 6. A trace disagreement rules out an exact unitary intertwiner of the full spectra. The two different inverse contact costs also preclude fixing a common nonzero trace discrepancy solely by changing the same oscillator source at both costs.

Choose the same angular basis at rest and moving, with no free rotation inside degenerate blocks. A sufficient additional block interaction is then

    Δ=(2D)⁻¹[B(0)−B(P)].

It is unique for equality of these matrices in that convention. A different intra-shell basis can change matrix elements, and equal eigenvalues alone are a weaker requirement. An unknown common invariant second-order interaction can change the rest spectrum as well. This prescription enforces the required motion. It is not a calculation of the missing irreducible crossed or two-loop diagrams.

### Is the source angular correction important?

Let f be the bare source. Put G₁=(2D)⁻¹V_d, a=Re h and b=(Im h)²/2, diagonal in radial labels. The assumed magnitude |1+s h| has series 1+s a+s² b. A true two-loop term in the production amplitude would also enter b. The two signs of propagation make the squared-mass residue vector proportional to √H times the source. In the rotated basis require the same on-shell production magnitude at every angle. Inverting that square root gives the following source through s²,

    f_rot = f+s g₁+s²g₂,
    g₁=(a−G₁) f,
    g₂=[b+3G₁²/2−a G₁−(2D)⁻¹(R_d+Δ)] f.

Returning to lab coordinates multiplies by O, giving g=g₁+Kf at first order and g₂+K g₁+(K²/2+L)f at second order. All zero-charge vectors √D f agree across boosts. This construction keeps the full first-order matrix and its off-shell entries.

* **bare** uses f without dressing.
* **rad** uses the projection of g along f in each shell at first order, equivalent to the LAW-0205 matching prescription. This is the main test.
* **ang** retains the full g without Δ or the second-order source. It changes P=6 shallow gap error from .013630 to .013667 at μ=.5.
* **ward** adds Δ and the second-order lab source. Vanishing first two variations are enforced in this control.

## Independent response and finite iteration

At energy E the neutral response is the sum of the two resolvent contractions at z=±E. Fit its value at rest to a cost c_m. Denote x=E². For one sign set A=(D−z)⁻¹, y=A f and let g,t be the actual first and second source coefficients and W the actual fourth-order matrix of that test. Then

    B₀=fᵀ y,  B₁=2gᵀy−yᵀVy,
    B₂=(g−Vy)ᵀA(g−Vy)+2tᵀy−yᵀWy.

The [evaluator](pair.py) differentiates the signed resolvents in x including their implicit normalization. For first-order matched cases, sum over signs and set X₂=[B₂(rest)−B₂(P)]/B₀′. With E=√(m²+P²), the gap and residue coefficients at s² are −X₂/[2E(T−E)] and [B₂′(rest)−B₂′(P)−B₀″X₂]/B₀′. This calculation does not use the shell expansion to evaluate the resolvent. At μ=.5, P=6 shallow radial, these are .013829 and .006062. Both coefficients vanish within 10⁻¹⁸ under the imposed correction.

At s=1 bracket the lowest root Q using positive-definite resolvent tests in Arb. Compare S=(T−Q)/(T−E) and residue ratio R=B′(rest)/B′(P), each to one with 1% tolerance. The finite iteration includes selected higher terms without controlling the omitted series.

| μ | P | Deep S−1 | Shallow S−1 | Shallow R−1 | Shallow S−1 after enforcing covariance | Corrected R−1 |
|---|---:|---:|---:|---:|---:|---:|
| .50 | 5 | .001190 | .012577 | .005587 | .001214 | .000545 |
| .50 | 6 | .001286 | .013630 | .006057 | .001333 | .000600 |
| .25 | 5 | .001408 | .018381 | .008092 | .003203 | .001479 |
| .25 | 6 | .001535 | .020081 | .008847 | .003528 | .001631 |

[Primary log](pair.log) keeps P=1 to 6, the thresholds from the given formula, both masses and all source variants. The radial shallow gap first fails at P=4 for μ=.5 and P=3 for μ=.25. The deep branch passes at every primary momentum. An externally imposed transformation resolves the finite target on this grid but does not establish the microscopic correction.

## An independent width test

**Analytical channel, certified intervals.** Charge conjugation excludes a single vector in the C-even contact. The C-odd fermion pair with a spectator vector is allowed and can annihilate to the second vector. In the local source completion the two vector orderings give the amplitude g C_ij ε^{μνρσ} ε_iμ ε_jν k_iρ k_jσ. The trace with γ₅ leaves the two external momenta and a mass factor, here one. Write w=(1,1/4) for amplitude weights, a_i for vector masses, m for the neutral mass. Then

    C_ij = q w_i w_j/(2π²) ∫ dx dy /
           [1−(1−x−y)(x a_i²+y a_j²)−m²xy],
    Γ_ij/g² = (2−δ_ij) C_ij² λ^(3/2)/(64π m³),
    λ=[m²−(a_i+a_j)²][m²−(a_i−a_j)²].

The domain is x,y≥0, x+y≤1. Set the width to zero at or below threshold. The factor of two for unlike modes is the absence of an identical-particle division. Both modes have positive weights. Longitudinal polarization components cancel by antisymmetry. [Evaluator](cuts.py) integrates the sharing fraction at fixed x+y with a quadratic antiderivative, then uses Acb quadrature. Interchanging the two external masses and taking the zero-mass arcsine limit are separate checks.

As in the prior calculation, set g²=1/B₀′(0,m) by the free projected auxiliary-field residue to estimate the leading s² width coefficient. This adds the assumption of a local pseudoscalar coupling with no independent two-vector contact. It does not bound higher orders or include the width back into the real-pole solver.

| μ | m | Light pair Γ | Mixed Γ | Total Γ/(2−m) |
|---|---:|---:|---:|---:|
| .50 | 1.50 | .00007639 | 0 | .000153 |
| .50 | 1.99 | .00010938 | .00000700 | .011638 |
| .25 | 1.50 | .00014331 | .00000288 | .000292 |
| .25 | 1.99 | .00013761 | .00000956 | .014717 |

Two heavy modes are always kinematically excluded. The μ=.5 mixed channel sits exactly at the deep threshold. The shallow width exceeds the 1% rest-gap tolerance already in the light pair term. [Resolution test](resolution.log) at μ=.5 gives shallow ratios .011504, .011638, .011627 at 6,10,14 radial nodes and .011628 using the continuous free derivative at radius cutoff two. Larger radii change the source normalization and would need an independent matching condition. The comparison does not establish an observed lifetime.

## Further attacks and limits

**Exploratory transverse vertex.** The [Pauli test](extension.md) uses the same vector masses and charges in the one-loop magnetic vertex for each leg. In the equal-radius rest shell let x be spacelike transfer and r the relative momentum. For mediator a,

    F₂,a(x)=q/(4π²) ∫₀¹ dt ∫₀¹ du
      t²(1−t)/[t²+a²(1−t)+x t² u(1−u)].

This is the spin-flip projection of the on-shell Dirac vertex after combining the two charged denominators into fractions tu,t(1−u). It agrees at zero with the static moment. [Acb and exact checks](pauli.py) use the angular antiderivative. Sum the two mediator terms with weights 1 and 1/16. By the Gordon identity the insertion on either leg is the original current minus its scalar Gordon term. The normalized singlet current contraction is 2−1/(1+r²). On the two legs together the scalar pieces subtract 2+(4r²−x)/[2(1+r²)] from twice this contraction, leaving x/[2(1+r²)]. Multiply by F₂(x) and the Born propagator for the additional attractive kernel. At equal radius all modes use the same boost. Transform the rest element by 1/γ and set different-radius contributions to zero in this diagnostic. It does not compute the full off-shell vertex or the Dirac electric form factor. At P=6 and μ=.5 the shallow radial error changes from .013630 to .013657. As expected, the trace difference does not change. The small shift in the coefficient reflects the relation between Hamiltonian and source normalization at fourth order.

**Resolution and forward cell.** At P=6 and μ=.5 the radial gap error is .016297 on 6×14, .013630 on 10×26 and .012779 on 14×26. The last two share their angular resolution. With 10×26 held fixed it reaches .06562 at μ=1/8 and 1.11447 at 1/16. The corresponding covariance-imposed errors are .01154 and .29223. A point weight on coincident transfer grows as μ⁻² even when the integral is finite. The [cell diagnostic](cells.md) repeats the previous frozen-numerator angular average and radial-bin integral for both mediators. Only the leading same-radius block is replaced by its radial singlet projection, leaving the regular polarization term unchanged. The angle-averaged denominator at radius y is log[(v+2ry)/(v−2ry)]/(4ry), v=μ²+2(√[(1+r²)(1+y²)]−1). [Results](cell.log) reduce radial errors to .012981, .012975 and .049900 at μ=.5,.125,.0625. The control discards angular components as well. There is no certified small-μ limit. Real soft radiation and inclusive measurements would be required there.

**Unresolved.** This is a partial fourth-order calculation. A full microscopic test needs the irreducible box and crossed exchange, off-shell charge and binding vertices, complete odd-sector propagation, two-loop production, dispersive counterpart of the decay cuts, photon and matter stress insertions including contact terms, and a consistent infrared and resolution limit. Current conservation and the invariant transverse loop do not specify the finite-wave transverse stress of the neutral state. The scalar response, pole and trace checks test necessary consequences of covariance. No microscopic restoration of the full boost or of the coupled angular generators is inferred.

## Reproduction and precision

Run `bash replay.sh` here with the parent requirements. [Lean](lean.log) proves the cleared integer implications for trace, equality and uniqueness. Z3 checks real constraints and SymPy checks the noncommuting rotation expansion, polarization integral algebra and the normalized vector series. The continuum reductions are analytical, outside those kernels. [Clifford contractions](spin.py) and [triangle code](vertex.py) are inherited from LAW-0205. Cholesky proposals and candidate eigenvalues are floating point. Sign, positive-definiteness, derivative and root claims use enclosing balls. An initial zero norm square root straddled zero at rest. The verifier now writes the exact self-difference there. No case was removed.

Numerical endpoint pairs use 10⁻⁹ ticks. [Primary](pair.log), [control](control.log), [Pauli](pauli.log) and [cell](cell.log) rows start with radial resolution, angular resolution, inverse light mass, then P except calibrations. Trace entries give trace and Frobenius norm of B(P)−B(0), norm of the radial and angular first-source difference and tr(2DW). Shell entries add the zero-based radius and give block trace, block norm, real and imaginary h. Calibrations specify method, mass in hundredths, cost and derivative. Coefficients give method and mass, followed by gap and residue coefficients at s and s². Bare second-order columns are zero placeholders because the first variation is already nonzero and the simplified second-variation formula is inapplicable. Score entries give method, mass, Q, S−1,R−1, (Q²−m²−P²)/P² and two pass flags. [Cuts](cuts.log) give the static Pauli and mass coefficients, then the decay rows including number of heavy daughter vectors, triangle, coefficient, unit-coupling width and projected width. Totals give Γ, Γ/(2−m) and the 1% gate. Production entries give real and imaginary h. [Resolution](resolution.log) gives mass tag, radial count (zero for continuum), derivative and ratio.
