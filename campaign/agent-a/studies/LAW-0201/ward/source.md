# Which current equality can survive interactions?

[Shift test](shift.md) · [Lean](Source.lean) · [Z3 and exact controls](shift.py) · [Results](shift.log)

## A conserved flavor current

Use the [unbroken rigid theory](README.md) with an external generator T of the flavor symmetry commuting with the mass matrix. An ungauged generator distinct from the common charge is available for multiple flavors. At a single free hypermultiplet the U(1) may be treated as global before gauging. Define

    μ₃=q†Tq−q̃†T* q̃,     μ₁+iμ₂=2 q̃ᵀ T q,    O=(μ₁+iμ₂)/2.

Use a Hermitian T and q̃ as a column of lower flavor indices. In the conservation-preserving current convention, the real linear N=1 multiplet relates the separated μ₃ correlator to the coefficient of the transverse current tensor. This unbroken supersymmetry relation is standard, see [Meade, Seiberg and Shih, equations 2.6–2.14 and 3.1](https://arxiv.org/abs/0801.3278). Unbroken SU(2) acting on the hypermultiplet scalar doublet (q,q̃*) gives equal diagonal triplet correlators and zero cross terms. Thus

    Z_T = ⟨μ₃ μ₃⟩ = 2 ⟨O O†⟩ = 2 B_T.

**Proved implication under those assumptions.** [Lean](Hyper.lean) checks the normalization. No Gaussian factorization was used. B_T now means the full connected response, not an undressed bubble. Polynomial ambiguities require matched supersymmetric local source terms. The nonlocal equality survives local changes. Unbroken symmetry, invariant vacuum, a conserved generator and a scheme respecting its Ward identity are essential. Equality alone does not give an absolute pole mass. The unequal scalar and fermion mass test in [split.log](split.log) demonstrates an explicit failure. This flavor response need not be the form factor of the field mediating the force.

## The gauged charge

Use an external copy b of the whole vector multiplet in the matter action through V+b and the corresponding shift of Φ. Leave the dynamical vector kinetic term quadratic. Work with nonzero modes, gauge-fixed transverse sources and the Euclidean auxiliary contour (imaginary coupling to a Hermitian moment map). Denote a fixed bare inverse kinetic coefficient by a. Local kinetic subtractions must follow the chosen split of the source and the kinetic term. Under translation of the integration variable U=V+b, including all partners, the remaining source action is quadratic in U−b. Differentiating −log of the integral twice gives

    K_conn = K₀ − K₀ G K₀,

with G the **full connected propagator**. This requires a translation-invariant measure, no obstructing boundaries, and the same source in every matter vertex including contacts. It applies to a noncompact Abelian kinetic action, not automatically to compact links. In a symmetric vacuum assume the parity-even quadratic inverse for the full vector multiplet is z(a+Z) on the transverse photon and a+Z on each auxiliary, with no independent mixing or supersymmetry-breaking terms. Here z=Q². This is the ordinary common superspace kinetic form with a possibly nonlocal form factor Z. Its one-loop check is in the [action audit](README.md). At higher orders it is a hypothesis on the regulated theory.

**Proved algebra and certified control.** Strip z from the transverse source kernel to obtain Y. With D the transverse propagator and B_conn the response to the complex moment map,

    D(z)=1/[z(a+Z(z))],
    Y(z)=a−a² z D(z)=aZ(z)/(a+Z(z))=2B_conn(z).

This distinction matters. For a=0 a shiftable source completely disappears from a nonsingular integral of this form. A nonzero irreducible induced response can coexist with vanishing connected response to this particular external shift. A directly coupled test charge instead exchanges D. Singular gauge integrals are outside the implication.

At a positive mass squared s, the residue R_B of B_conn and residue R_D of D satisfy

    2 R_B = a² s R_D.

The same relation holds between spectral densities on positive-mass cuts. Multiplication by z at the pole z=−s fixes the sign. A massive neutral pole in this gauged response therefore requires a spin-one partner visible to a transverse test current if a is finite and positive. A free massless photon alone cannot supply it. Analytic contact shifts can upset a polynomial equality but cannot remove a massive residue. Additional sources or a different neutral flavor can evade the test.

## Positive countermodels for mass identification

Take Z=c/(z+t) with c,t,a>0. This is a rational quadratic response model with a positive spectral weight, without a claimed dynamical hypermultiplet realization. Put s=t+c/a. The connected neutral weight is c/2 at s. The propagator is

    D(z)=[t/(as)]/z + [c/(a²s)]/(z+s).

The two positive coefficients sum to 1/a. A pole of Z itself becomes a zero of D. Holding e²=t/(as), choose a=(1−f)/e², t=s(1−f), c=as f for 0<f<1. [Exact rational tests](shift.log) use both former masses, e²=1/8,1/4, f=.01,.10,.50 and z=1/16,1/4,1,4. Each row lists mass, e², 100f, a, t, connected neutral weight and massive photon weight. At fixed e² a transverse work measurement at nonzero z can distinguish these examples. No claim is made that they match every momentum. In the a=0 contact limit D=1/c+t/(cz), which retains a nonpropagating constant. An initial SMT check mixed absolute and fractional residues and returned SAT. Correcting both fractions to the same normalization gives the sum above. The probe requires calibrated sources, momenta and an input spacetime metric.
