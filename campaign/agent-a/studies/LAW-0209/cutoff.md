# Where does the finite-spectrum model become unstable?

[Forecast](plan.md) · [Threshold protocol](critical.md) · [Radial certificate](critical.py) · [Physical bounds](static.log)

**Decision.** For the five-group LAW-0208 example extrapolated as a static Hamiltonian, even a cutoff at the unreduced Planck mass is safe at 1%. The onset of a very deep spurious state occurs only at an extraordinarily high cutoff. The mathematical instability at infinite cutoff is real in this model. These are diagnostics of the assumed extrapolation. Relativity, additional matter and a microscopic short-distance theory would matter long before this scale.

## One regulated interaction

In tower units take the k=5 base with magnetic compensation at η=0 from [LAW-0208](../LAW-0208/budget.md), m the electron mass and Q=k². Define X=z(Q)/Z with X(0)=1 and use transverse Maxwell kernel Q[η+(1−η)X]. This scan rescales the whole induced susceptibility uniformly while holding the visible masses fixed. The previous .01 refit changed masses. At fixed η the regulator under test acts on the **probe**. Couple a conserved probe current to A through a spatial heat kernel G=exp(∆/2Λ²). Gauge invariance follows by integrating J·G∂χ by parts. Equivalently in flat space replace A by GA in the probe covariant derivative and transform the matter by the phase eGχ. Keep the seagull from the same derivative. A preferred rest frame and finite size are supplied. This regulates static exchange. It is not a gauge-covariant regularization of all interacting loops.

For a finite positive discretization X=Σwᵢ tᵢ/(Q+tᵢ), Σwᵢ=1, introduce massive vector fields with gauge-invariant Stückelberg masses and kinetic mixing sqrt[(1−η)wᵢ] with A. Eliminating them gives the stated kernel. The kinetic Schur complement is η. For η>0 diagonalize and quantize the positive oscillators. For η=0 eliminate the constrained nondynamical combination, retaining its local current interaction. See the [independent construction](rival/README.md). The static relative Hamiltonian after subtracting isolated self energies is

    H=p²/m−q FourierInverse[exp(−Q/Λ²) Dη(Q)],
    q=4πα,   Dη=1/{Q[η+(1−η)X]},   B₀=mα²/4.

The [base moments](static.py) give D₀=1/Q+C+R(Q), C=43.59818447 and R=∫dν/(t+Q), positive. With M_j=∫tʲφJ, C=Z/M₀, ∫dν=ZM₁/M₀²−1=173.4710. The separated remainder obeys the [prior Hardy estimate](../LAW-0208/photon.md) with c<.000147692 using the 10⁸ GeV split. For A=C+R,

    Dη−1/Q=(1−η)A/(1+ηQA).

The excess lies between (1−η)C/(1+ηQC) and that quantity plus R. A pointwise momentum inequality alone need not order position potentials. Here all Fourier kernels are nonnegative. Replacing a trial state's momentum wavefunction by its modulus leaves kinetic energy unchanged and can only increase the attraction. Thus an upper kernel bounds the maximum binding. Conversely for any lower-kernel trial take that modulus before transferring it to the full kernel.

## The two thresholds

At η=0 the smeared contact is a Gaussian potential. At Λ=∞ the remaining lower kernel for η>0 gives a Yukawa potential. In dimensionless radial coordinates each becomes −gV with kinetic term −d²/dy².

| Limit | y | V | g | Certified nonnegative at | Negative trial at |
|---|---|---|---|---:|---:|
| Gaussian | Λr/2 | exp(−y²) | 2mαCΛ/√π | 2.68 | 2.69 |
| Yukawa | r/√(ηC) | exp(−y)/y | (1−η)mα√(C/η) | 1.677 | 1.69 |

**Analytical reduction and validated ODE.** Start u(0)=0, u′(0)=1 with u″=−gVu. Exact energy u′²+gVu² decreases from one, so |u|≤y. For the safe test the code verifies u′ stays positive on each step by subtracting g times step length times an upper bound on yV. Beyond the final endpoint A it subtracts g∫_A^∞yV. A globally positive solution implies a nonnegative radial form via the ground-state transform. Angular barriers are nonnegative. In the negative test use the computed solution through A then decrease linearly to zero over 10⁶. Integration by parts bounds the numerator by u(A)u′(A)+u(A)²/10⁶. The norm squared is at most A³/3+10⁶u(A)²/3. Both trials have Rayleigh quotient below −10⁻¹¹.

[Arb checks](critical.log) use degree 32 Taylor polynomials on steps ≤1/32. Expand exp(pz+qz²) in local z∈[0,1], enclosing the omitted terms on radius 8 by exp(8|p|+64|q|)/(7·8³²). In the Yukawa case multiply the ODE by y before solving the coefficient recurrence. Include the highest uncanceled term of y u″. At zero the polynomial and residual vanish to first order, permitting division by z. Elsewhere divide by the left endpoint. For residual f the square root of the error energy increases by at most ∫|f|, by monotonicity of V. Include both the energy jumps at midpoint resets and accumulated displacement jumps. These are interval certificates conditional on the stated differential argument.

## From an isolated UV test to the atom

Split momentum at K=10⁶m. Write l,h for the norms of the corresponding pψ components. In units of 1/m the low UV term is at most d l² with d=qCmK/(2π²) by Cauchy on the ball. The high term is bounded by (g/g_safe) h². The isolated comparison potentials are nonnegative as attraction forms, so cross terms increase the two coefficients by factors (1+1/ε) and (1+ε), respectively, ε=.0002. The remainder costs c(l²+h²). By Hardy, Coulomb high and cross terms together cost at most w l²+2w h² with w=2αm/K. Retain the low Coulomb term exactly.

Thus if g≤g_safe(1−c−2w)/(1+ε), the high coefficient is affordable and the low effective kinetic coefficient is 1−c−w−(1+1/ε)d. This bounds the binding increase by .000147728 of B₀. At Λ≥m the unsmeared Coulomb trial bounds any binding loss by 2(mα/Λ)², using 1−exp(−x)≤x and the Coulomb density transform. At the deep-state thresholds the compact trial in physical units already gives over 10⁸⁵ B₀ of binding. All numerical directions below round conservatively.

| Parameter | Within 1% | Miss by deep state |
|---|---|---|
| Λ/M_P at η=0 | m≤Λ≤6.06090×10²³ M_P | Λ≥6.08564×10²³ M_P |
| η with Λ infinite | 4.25732×10⁻⁴⁹≤η≤1 | 0<η≤4.18915×10⁻⁴⁹ |

The intervening bands remain undecided. The η=.01 fixed-spectrum control passes with g≈1.08×10⁻²³. At each fixed finite Λ both limits in the susceptibility are regular. With the finite spectrum held fixed, removing both protections in either order leads to unbounded binding. For any target depth take a fixed Gaussian trial attaining it at full induction, then use convergence of its expectation. Monotonicity of the positive Fourier kernels on momentum-modulus trials extends the miss along every joint approach. At fixed η>0 the high-momentum exchange is Coulomb-bounded. At fixed finite Λ the potential is bounded for every η. Changing the spectrum itself yields the different, noncommuting limits in [the independent review](rival/README.md).
