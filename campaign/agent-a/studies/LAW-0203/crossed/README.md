# Can two photons supply the missing boost?

**Certified finite counterexample.** At P=2 the three-node strip needs a **+0.015209** correction to its moving-minus-rest trace at fourth order. Its explicit two-photon dynamics gives **−0.107984**. With spacing halved the equal-radius Born amplitude is nonzero and the sign still fails. Independent elimination and log determinant checks agree. Thus recoil, crossed terms and normalization by themselves do not imply the required transport. This tests a specific truncated action. It does not compute the fourth-order kernel of the full spin and angular model.

[Original forecast](plan.md) · [Follow-up](extension.md) · [Algebra and Z3](algebra.py) · [Strip](strip.py) · [Results](strip.log) · [Light front](front.py) · [Rotation results](front.log)

## Which boost identity constrains the dynamics?

Use a continuous external momentum P and a smooth finite Hermitian energy H(P) acting on internal states. On smooth wave packets supported inside the momentum interval take

    K = i H ∂P + i H′/2 + A,      A=A†.

This includes the internal connection. In this class [K,P]=iH fixes the derivative coefficient and leaves A free. It holds **even with an incorrect source**. The algebra script expands the commutators in noncommuting symbols at every order 0 through 4 in the vertex. The second test gives

    [K,H]−iP I = i (H²−P² I)′/2 + [A,H].

A closed isolated band must have constant trace of H²−P² I. Tracing kills all connections. At P=2 the integrated order-four discrepancy divided by i in the unit strip is −0.0615964. No internal connection can remove this residual. In particular, at some momentum the order-four residual operator has norm above 0.01026 (divide the absolute integral by interval length 2 and rank 3). This last step uses ordinary continuous calculus. Analytic band elimination at zero coupling is legitimate uniformly on the compact interval because free energies in the pair band are separated from one and two photons. In fact the highest pair energy is 2E(h), below both E(h)+E(0)+h and 2E(0)+2h for spacing h>0. The Hermitian representative comes from orthonormalizing the invariant graph. Its eigenvalue trace equals that of the graph representation used below.

For a separable squared-frequency contact −2uu†/cost, the trace changes by −2‖u‖²/cost. A **single** moving source independent of cost cannot repair the same trace defect at two distinct costs. Z3 checks this subtraction. A cost-dependent operator or new degrees of freedom could change the result. A few measured poles can still pass even when the full trace fails.

## Instant strip and inputs

Use two positive-energy planar Dirac lines, mass one, one spin sector, charges Q₁,₂=±√(1/8). Let z=P/2. Each has momenta (x,z) with x in {−h,0,h}, energy E(x)=√(1+x²+z²), and unit spinor proportional to (E+1,z+ix). Its Hamiltonian is xσᵧ+zσₓ+σ_z. The single transverse polarization along z couples to σₓ. Photons travel along x, with k=±h,±2h and frequency |k|. Impose zero total x momentum. The photon, one-particle and pair weights are conventions in this finite action. Use unit relative mode weight and γ(x)=E(x)/√(1+x²). The vertex J(t,x,O) on a line is the spinor matrix element of O times [γ(t)γ(x)]^(1/4). Use the following Coulomb-slice Hamiltonian, with λ multiplying each charge.

* At emission x→t the coupling per λ is −Q J(t,x,σₓ) √(n_k+1)/√(2|k|), with k=x−t. Absorption is its adjoint.
* At order λ², instantaneous exchange in every photon sector is Q₁Q₂ times the product of density vertices J(I), divided by transfer squared. Drop zero transfer. The opposite charges give attraction. Add the one-body diagonal on each leg that cancels its second-order self-energy on shell, summing squared emission amplitudes divided by the positive intermediate energy excess. At order λ⁴ separately subtract the remaining isolated one-leg shift computed with the other charge switched off. This deliberately supplies the full moving one-body band. The recoil study tests that input independently.
* The interaction is linear in the physical transverse mode. There is no independent transverse quadratic vertex. As in the earlier projected theory, nonlocal kernels can act on longitudinally dressed charges exp(−iQχ)ψ where A=A_T+∇χ, with the matching temporal derivative. Undoing the dressing conjugates the kernel, generating longitudinal contacts which vanish on this slice. This specifies a reduced physical-mode model. No local microscopic seagull, sea, negative-energy matter, extra spin channel, or photon with z momentum is inferred.

The λ² canonical exchange between distinct no-photon pair nodes x,y is

    U_xy = Q₁Q₂ ( |J(I)|²/(x−y)² − |J(σₓ)|²/[(x−y)²−(E(x)−E(y))²] ).

Both lines may emit. At equal radius the unweighted projector contractions are (1+z²)/E² and (x²+z²)/E². The difference gives (1−x²)/E². Multiplying by γ and the sum of free pair energies 4E removes all P dependence, as required for the squared block. At h=1 this entry vanishes. At h=1/2 it is −0.3354102 after all factors. Both free and Born tests therefore survive before testing the next order.

## Elimination including crossed and folded diagrams

In the 0,1,2 photon spaces of dimensions 3,6,12 write free energies D,Q,R, emission blocks A,B, instantaneous plus one-body terms C,F in the first two spaces, and fourth-order one-body term T. These letters are local to this calculation. Write S_Q(X)_ai=X_ai/(D_i−Q_a), likewise for R. If the invariant graph over pair coordinates has photon components λL+λ³L₃ and λ²M, the full Schrödinger equation gives

    L=S_Q(A),      V=C+A†L,      M=S_R(BL),
    L₃=S_Q(B†M+FL−LV),           W=T+A†L₃,
    H_graph=D+λ² V+λ⁴ W+O(λ⁶).

The −LV term accounts for energy dependence and normalization. The canonical second-order matrix is U=(V+V†)/2. The exact order-four coefficient of the low trace of H² is tr(V²+2DW). Subtract tr(U²) to find the dynamical correction to the pure Born square. Two photons suffice for this coefficient since returning from three requires six linear vertices.

As an independent evaluator, take G=(s−Q)⁻¹, J=(s−R)⁻¹, M(s)=C+A†GA, N(s)=T+A†G(F+B†JB)GA. Expanding the logarithm of the Schur determinant and integrating by parts gives the sum of residues at the low poles Dᵢ of

    2s Σ_i N_ii(s)/(s−D_i) + s Σ_ij M_ij(s) M_ji(s)/[(s−D_i)(s−D_j)].

Repeated poles require the derivative, including M′=−A†G²A. The two evaluations use the same vertices and agree in narrow Arb enclosures. Ordered paths separately count 12 crossed exchange contractions, 12 ladder contractions and 80 others in the simultaneous sector, including both choices for identical photon labels. Two exchanges are crossed when the two matter lines see opposite orders of the photon labels. Their sum reproduces the bosonic matrix calculation.

| Spacing | P | Required correction | Supplied | Residual | Residual without crossed exchange |
|---|---:|---:|---:|---:|---:|
| 1 | 1 | .006282 | −.032023 | −.038305 | −.035058 |
| 1 | 2 | .015209 | −.107984 | −.123193 | −.096260 |
| 1 | 3 | .020596 | −.218890 | −.239486 | −.132303 |
| 1/2 | 2 | .404492 | −4.001478 | −4.405970 | −3.087704 |

These are coefficients including charge powers. No perturbative remainder bound at λ=1 is claimed. The large half-spacing values warn against using this as a converged spectrum. In the strip log, Representation is tr(V²−U²), Instant includes the second-order one-body insertions, Fold is the −LV contribution, Two is the simultaneous term, and OneBodyCT is tr(2DT). Removing Two alone holds counterterms fixed. At P=2 and spacing 1 this changes the residual from −.123193 to +.342060. A fully rematched one-photon theory is a separate model.

## Light-front cross-check

**Certified separate Born projection.** Use p±=p⁰±p_z. For each relative node k choose transverse (x=k,z=0) or longitudinal (x=0,z=k) momenta in the pair rest frame. With ε=√(1+k²), boost the two spinors of norm √(2ε) by exp[σₓ log(P⁺/(2ε))/2]. Thus p₁,₂⁺=(ε±z)P⁺/(2ε), p₁,₂⁻=(1+x²)/p₁,₂⁺. The momentum fractions and x do not depend on P⁺. Compute both on-shell currents j,l with these spinors. For a transfer from line 1 to 2 write the common plus and transverse differences as p,x, and the minus differences on the two lines as m,n. Let v=pm−x², w=pn−x². Each current obeys its own Ward identity. The instantaneous and transverse factors combine to give

    j⁺ l⁺/p² + (jˣ−x j⁺/p)(lˣ−x l⁺/p) (1/v+1/w)/2
      = −j·l (1/v+1/w)/2 − j⁺l⁺(m−n)²/(4vw).

Z3 checks the cleared algebra. Use the continuous right-hand side even for p=0. This is a zero-mode prescription, without an additional singular contribution. The rival replaces the mean propagator with 2/(v+w) on the left, giving −2j·l/(v+w) on the right. Both are invariant under longitudinal boosts since j⁺,l⁺ scale by the boost and m,n inversely. Both also agree on the equal-radius exchange.

Multiply this result by −weight/(8√(εᵢ εⱼ)) for the off-diagonal squared-mass kernel. The symmetric external normalization matches the instant on-shell factor. The diagonal is 4ε². Subtract a rank-one contact a ff† with fᵢ=√εᵢ, a⁻¹=Σ fᵢ²/(4εᵢ²−M₀²). This calibrates M₀ at **zero charge**. The two orientations, denominator rules and boosts use identical a at a given spacing and target. This is an explicit reduction, with no derivation of the contact from QED.

| Spacing | Weight | M₀ | Gap L/T, mean propagator | Gap L/T, mean virtuality |
|---|---:|---:|---:|---:|
| 1 | 1 | 1.50 | 1.278183 | .996390 |
| 1 | 1 | 1.99 | 3.163669 | .985567 |
| 1/2 | 1 | 1.50 | unstable | unstable |
| 1/2 | 1 | 1.99 | 1.415884 | .999497 |
| 1/2 | .01 | 1.99 | 1.024398 | .999961 |

The gaps are 2−M in the fitted one-body convention. P⁺=1,2,4 agree within the interval checks, yet exact transverse and longitudinal binding differ. The signs and sizes depend on off-shell elimination and weights. Thus even a pass under all kinematic boosts cannot guarantee a successful rotation test. This comparison does not isolate a preferred physical time slicing. It changes the truncation as well. Restoring the missing spin sector, higher Fock sectors and regulator symmetries could change the verdict.

Run `bash replay.sh` here. Arb/Acb calculations use 190-bit precision. Integer entries for the two physical logs are lower endpoints in their stated units with an upper endpoint one unit larger. A printed zero denotes an interval containing zero within 10⁻⁴⁰. Equality checks on computed matrices test consistency within the stated precision. Exact identities follow from the displayed algebra. During development Arb exponentiation of an interval straddling zero returned an undefined value. Direct multiplication fixed the denominator. Explicit real projection after checking the imaginary enclosure replaced a rejected comparison of complex balls.

### Can one interpolation repair rotations?

**Certified exploratory exclusion under the [stated conditions](interpolation.md).** In both orientations reflection exchanges the two endpoint nodes. Transverse reversal complex-conjugates the spinors, exchanging the lines, and the transverse current flips under conjugation. Longitudinal reversal exchanges the lines with real spinors and purely imaginary transverse current. In each case the scalar contraction and the product of plus currents are real and unchanged. The common endpoint coupling is −(1−h²)/(8h²√(1+h²)) before weighting and contact. Only the two equal, negative center-to-end couplings b differ. In the even subspace they produce the entry √2 b between the symmetric endpoint and the center. The odd endpoint lies no lower than the bare even endpoint since the final endpoint coupling is nonpositive. The lowest eigenvalue therefore decreases strictly as |b| increases, by the two-by-two quadratic formula. A common attractive contact and positive weight preserve the ordering whenever the spectrum is stable.

For t times the mean propagator plus (1−t) times the propagator of the mean, equality of measured binding thus requires t=−Δ_V/(Δ_G−Δ_V), where Δ is the transverse minus longitudinal center-to-end element. The required fractions are in [.0152609053,.0152609054] and [.0015579339,.0015579340] respectively. **No one constant mixing fraction repairs both spacings exactly.** A momentum-dependent kernel remains possible. These calculations do not preclude passing a finite tolerance at sufficiently small weight.
