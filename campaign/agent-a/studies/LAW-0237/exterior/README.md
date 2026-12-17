# The vacuum tide with unequal clocks and radial motion

[Design](plan.md) · [Tilt algebra](tilt.py) · [Solver results](tilt.log) · [Finite shell](shell.py) · [Additional test](added.md) · [Arb results](shell.log) · [Prior tensor reduction](../../LAW-0236/tide/README.md)

**A regular positive central scalar action can coexist with a growing exterior disturbance at the same mean load.** For A=1/4, B=−4 and a visible leaf-to-hub time ratio 1/2, the leading cold core passes both scalar signs. A local, weak-field vacuum shell at T=1000 has a radial pole with 26.4327050199 < Im ω/q_hub < 26.4327050202. This statement concerns the principal equations, under the scale assumptions below. There is no cosmological or full finite-mass matching in this test.

## Scope of the large-load argument

Use the [previous family](../../LAW-0236/family.md), signature −+++, m=1 in the equations, c=p/(1−2p), p=.0086543123993, and separately conserved matter. First take the weak decoupling limit at fixed T=2GM_body/(p m²R_L³), then the large-load limit. Assume a regular scalar map with no background vector or incoming gravitational radiation. The source is a spherical object on L. The hub and the other leaf have curvature o(T) in mass units and all maps and their inverses stay bounded. In the external, weak Newtonian rest frame assume the leading L curvature is the ordinary monopole tide. These hypotheses exclude rapid gravitational variation at order T, a second compact source, or a cosmological field of comparable local curvature. The motion considered here is in the link map. Its time ratio need not be near unity.

Use Cartesian indices 0,1,2,3 for time, radial and two tangents. Analytically continue the time index to represent the Lorentzian Hessian by a symmetric matrix L with diagonal (t,s,d,d) and time-radial entries iℓ. The diagonal entries are the time, radial and angular map derivatives minus one. Let U_ij denote the second derivative along axis j of the mixed metric perturbation h_i, divided by T. At leading order U has rows (0,−2,1,1) for i=0 and its negative for each spatial i. For each ordered pair i≠j let M be the 2×2 submatrix of L complementary to both indices. The first scalar variation of −Σ h_i V_i/2 with V=e₁+A e₂+B e₃ on the three other indices gives the leading equation

    Σ U_ij (1+A tr M+B det M) = −2B[(d−s)(d−t)+ℓ²] = 0.

Vary twice and integrate the antisymmetric minors by parts. As in the [parent calculation](../../LAW-0236/tide/README.md), third derivatives of the map cancel. The term weighted by U_ij inserts (A I+B adj M)/4 on the two complementary axes. Summing gives the direct quadratic coefficients divided by T in leaf coordinates,

    D₀₀=B(d−s)/2,    D₁₁=B(d−t)/2,
    D₂₂=D₃₃=B(s+t−2d)/4,    D₀₁=iBℓ/2.

[SymPy](tilt.log) verifies these identities, the trace zero and the vanishing time-radial determinant on the leading equation. The bounded terms from the hub curvature and inverse map cannot supply an order-T correction. Gravitational exchange for regular finite maps depends on the gradients of the map and the kinetic shares. For fixed principal wave directions away from other characteristic denominators it is O(1). This last condition matters for a tilted map. The temporal and spatial tests require a common admissible time slicing and regular constraint elimination in the material frame. A singular choice of covector or dynamical background comparable to the wave frequency lies outside this argument.

A positive kinetic coefficient in real time and positive static gradient energy require all four diagonal entries nonpositive in this Wick convention at leading order. The time–space cross term cancels out of the energy expressed in velocities. Their sum is zero, so all must vanish. For B≠0 this requires t=s=d and then ℓ=0 by the background equation. Any fixed nonzero limiting anisotropy or drift therefore spoils at least one of these signs under the stated assumptions. This is a material-frame energy test. A different time generator can give different energies. In particular, the leading radial-time determinant is zero, so no growth rate is inferred from leading signs alone.

For B=0 the leading tidal test is silent. In the cold screened balance 2W=J with J=1+2Ad+Bd² and W=1+A(t+d)+Btd, B=0 requires 1+2At=0. A conformal time and angular map also gives W=J, forcing J=0 on that balance. These are restrictions only where the cold balance applies. A vacuum map could approach a conformal root with other subleading conditions, or change rapidly at the material surface. Neither possibility is excluded by this algebra.

## A finite shell with constraint elimination

For a diagonal, constant time map a_i on each leaf take a_L=1/2, a_R=1. Use t_i=a_i−1, d_i=b_i−1, b_i=R_hub/R_i, and the same A,B on both links. At t_L=−1/2,d_L=−1/4 the dense cold root has J=5/8, W=5/16, A+Bd_L=5/4 and B(t_L−d_L)=1. The clock difference allows both central scalar coefficients to be positive at leading order. Choose no flux, vanishing material pressure to leading weak order and zero central integration constants. For a finite compact source the core pressure can be of relative order the compactness. Define

    M(d)=d+A d²+B d³/3,    P(t,d)=t+2d+A(2td+d²)+Btd²,
    Z_i=T_i+M(d_i),     T_L=T,    T_R=0,
    H=c Σ M_dual(1/b_i−1),    V=c Σ P_dual(1/a_i−1,1/b_i−1).

The dual coefficients are 1−A and 1−2A+B. The weak static radial equations are

    F_i=J_i [a_i b_i (H−V)−Z_i+P(t_i,d_i)]+2W_i (Z_i−b_i²H)=0.

To see the lapse factor, the radial Bianchi equation contains the hub lapse gradient divided by the leaf lapse. It is a_i times the hub log gradient. The radial Einstein equations give the log gradients proportional to Z_i−P_i and H−V. The time equations integrate to M and its dual because d(R³M)/dR=R²[3M+J R b′]. Differentiating F=0 with dT/d ln R_L=−3T determines the radial derivatives for a vacuum shell. Use ζ_i=b_i+db_i/d ln R_i. [Arb](shell.py) verifies strict interval Newton inclusion at b_L≈.75025125 and b_R≈1.00655193. Both radial derivatives ζ are positive and all tested J,W positive. The slow force factor (Z_L−P_L)/T is 1.00058333 and the spatial factor Z_L/T is .99978662. This is a local branch test with prescribed integration constants. Continuation from an expanding solution has not been established.

The code adapts the previous response on both sides of each edge. Let g=(a_i,ζ_i,b_i,b_i), l=g−1, h=1/g−1 componentwise. The leaf and hub wave momenta squared at imaginary frequency are (a_i²w,g_j²) and (w,1) respectively, w=(Im ω/q_hub)². For each transformed source J(Q), transversality removes the longitudinal gauge terms, leaving the bilinear Einstein response

    [tr(J₁J₂)−tr(J₁)tr(J₂)/2]/(2Q²).

Add the direct scalar terms above with the exact Hessians, plus the second inverse-map variation on the hub, as detailed in [LAW-0236](../../LAW-0236/tide/README.md). Multiply the leaf contribution by 1/(a_i ζ_i b_i²) for hub volume and include common-hub exchange with weight c. All Einstein denominators are strictly positive for these Euclidean momenta. An independent check differentiates the radial flux at fixed hub coordinates. Its quadratic coefficient is

    −[b_j² ∂F_i/∂b_j + 3 b_L T δ_iL δ_jL ∂F_L/∂T]/(4a_i b_i³).

Each difference from the exchange calculation encloses zero with radius below 10⁻⁶. The [results](shell.log) in hub-volume units are

| Local test | LL coefficient | Determinant | Sign |
|---|---:|---:|---|
| Vacuum radial | −1334.2035 | 997.99 | negative definite |
| Vacuum angular | +665.7929 | −498.02 | indefinite |
| Vacuum time | +1.90951 | −1.40909 | indefinite |
| Isotropic center time | −2218.0784 | 1636.71 | negative definite |
| Isotropic center space | −1332.8637 | 996.99 | negative definite |

Negative definite is the healthy sign in these Wick variables. The center comparison sets dT/d ln R_L=0 before rebuilding the Hessians. The center and vacuum rows are distinct local backgrounds at the same load. For the radial vacuum test, interval endpoint signs at the logged w bracket prove an imaginary pole by continuity. Its time scale is much shorter than the nominal spatial wave period. A physical test consequently needs the growth frequency and both leaf and hub momenta below their local cutoffs while resolving background variations. No such cutoff is proved here.

[Z3](tilt.py) runs five unsat and three sat checks. An initial core-gradient sign error encoded B(d−t)>0 and gave sat. The retained reversed-sign control is realized by the parent k=4 cold root. The physical central gradient coefficient instead has sign B(t−d), as follows from the same spatial minor calculation with isotropic source Hessians. The cold branch then needs B<0 if both leading central signs are strictly healthy and J>0. The conformal and zero-B satisfiable examples test only the leading tidal equations.

Run **bash replay.sh** with the study dependencies. All duration, length and wave-number inputs use the specified metrics. No derivation from counts alone is established. A fundamental metric with the same records remains allowed.
