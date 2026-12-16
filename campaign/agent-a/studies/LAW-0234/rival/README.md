# A one-leaf inverse test and the limits of an Einstein rival

[Initial protocol](plan.md) · [Follow-up](extra.md) · [All-coupling screen](screen.md) · [Tests](challenge.py) · [Log](challenge.log) · [Action](../../LAW-0232/nonlinear.md)

**Independent objection.** Unconstrained Einstein stress can absorb the full linear gravitational record. There is a sharper result for ordinary barotropes. A smooth interior maximum of C above one rules out the entire class of positive-enthalpy, separately conserved, gradient-stable Einstein barotropes in a spatially flat universe. This follows already from the matched expansion. Perturbations give a second test using the directional dependence of focusing.

## A sign obstruction independent of the Newton calibration

Let R=3H_L² denote the total Einstein density in curvature units here, P=(1−C)R/3, C=Ricci scalar/(3H_L²), and prime denote d/d ln a_L. Thus R′=(C−4)R. A perfectly matched Einstein background has

    P′/R′ = (1−C)/3 + C′/[3(4−C)].

For any collection of separately conserved barotropes P_j(ρ_j), each with positive enthalpy h_j=ρ_j+P_j, the same derivative is Σ h_j c_j²/Σ h_j, with c_j²=dP_j/dρ_j. A constant vacuum term drops out. Stable adiabatic fluids with subluminal or luminal propagation require this ratio in [0,1]. This is a necessary test. The total derivative is generally different from an individual propagating sound speed. An entropy perturbation, a varying gravitational calibration, nontrivial energy exchange, additional stresses or a nonbarotropic field can invalidate the inference. For example, a scalar field can have a negative adiabatic derivative and a healthy rest-frame sound speed.

The [parent bounds](../../LAW-0233/certificate.md) give an interior peak 1.13771 ≤ C ≤ 1.139 on the reference trajectory. Both end values are smaller. The positive lapse ensures ln a_L is a valid parameter. At this peak C′=0, giving −.04634 < P′/R′ < −.04590. Consequently even allowing different positive constant Newton calibrations and arbitrarily many positive-enthalpy stable barotropes cannot reproduce that full expansion in flat Einstein gravity. This analytical inference is conditional on the parent branch and its bounds. The peak lies inside the parent's kinetic and gradient sign window. Its dynamical viability is a separate question.

Independent numerical checks use the homogeneous constraints directly and two centered log steps. The last column assumes g=G_lab/G=1 and subtracts the measured visible radiation before forming the derivative.

| f | E/p | Total P′/R′ | Hidden P′/R′ |
|---|---:|---:|---:|
| Reference | 10.36560 | −.045907 | −.057697 |
| Reference | 803.222 | 1.166579 | 1.195281 |
| 27/32 | 2.17588 | .167550 | .117586 |
| 27/32 | 42.17764 | 1.165537 | 1.377386 |

The two larger-load probes lie inside the respective published kinetic boundary brackets, with no claim about which side of the zero they occupy. A total ratio above one disallows the causal barotrope mixture even before choosing g. For a single hidden barotrope plus visible radiation, the total is u/3+(1−u)c_X² with u the visible fraction of total enthalpy. Z3 checks the mixture inequalities. The numerical values here carry no interval certification.

There is also a sharper energy test at the exact reference event. In curvature units the hidden density is R−gρ_L and the hidden enthalpy is [(4−C)R−4gρ_L]/3. Here m=M=1. If g=1/p, then R=gρ_L, so this enthalpy is −CR/3≈−6.2236×10⁻⁷. Even unrestricted ordinary hidden matter satisfying the null energy condition cannot match this point at that calibration. At g=1 both are positive and a smooth dark barotrope passes the local derivative screen at the three dilute reference probes. A calibration must be justified independently.

### A constructive escape

Give the hidden component a canonical scalar rather than a barotropic closure. On any interval with h_X=R+P−4gρ_L/3>0, set dφ/dτ_L=√h_X and V(φ(τ_L))=[R−P−2gρ_L/3]/2. The scalar energy and pressure now match the target after subtracting the visible radiation. Since φ is monotonic, this defines a potential. Conservation gives the scalar equation by dividing by dφ/dτ_L. Its perturbation principal speed squared is one because the kinetic term is canonical. In particular at g=1 the measured visible fraction of enthalpy is below .04 at the reference peak probe. By smoothness this construction works locally around that probe where the barotrope fails. It spends a free potential fitted to the expansion and need not match any perturbed reading. In particular it fails the nonzero directional test below.

## Exact inverse using one metric and resolved matter

Use the [two link equations](../../LAW-0232/nonlinear.md) in mixed indices. The left observer is given the whole metric g_L and its matter tensor T_L in a neighborhood, constant p, r=1−2p and the dimensional scales m=M=1. There is no hub matter. Define

    D=G_L−T_L/p,                S_L=D+(1−tr D/3) I,
    g_C=g_L S_L²,               A_R=2I−S_L/det S_L−(r/p)G_C,
    S_R=A_R/(det A_R)^(1/3),   g_R=g_C S_R^(−2),
    T_R=p[G_R+(tr S_R−3)I−S_R].

Here G_j is the Einstein tensor of the reconstructed metric at each step. Indeed D=S_L−(tr S_L−3)I and the hub equation gives A_R=S_R/det S_R. In four dimensions det A_R=(det S_R)⁻³, which fixes the positive root. No commuting-matrix assumption is required. Singular or wrong-branch square roots, a failed Lorentz signature or the wrong right-hand matter tensor can all reject the tree. For X² radiation require tr T_R=0, a timelike positive-density eigenframe, equal spatial pressures ρ_R/3, conservation and an irrotational field realization. These are necessary conditions. The checks use a rational noncommuting matrix pair, with a perturbed hub as a failure control. They verify the inversion algebra, without asserting a geometric solution for that matrix pair.

This turns the second sector into a differential consistency condition on the visible one. It demands up to six derivatives of the visible metric and four of its matter. It cannot be recovered from one echo, and high-frequency measurement errors will be amplified. A finite neighborhood and a common fit to its tensors cost extra records.

In flat homogeneous radiation this simplifies to a usable two-epoch test. With y the left scale relative to the hub and v the right scale relative to the hub,

    y = [1+H_L²−ρ_L/(3p)]⁻¹,      x = 3(H_L y)²,
    v³ = 2 + rx/p − y³,
    e_R/e_L = p v²[x+3v(v−1)]/(ρ_L y⁴).

They follow by solving the two density constraints. Neither a hub clock nor the right-hand scale is a measured input. The reconstructed ratio must be constant in time. It remains an inferred initial condition. The test requires a fixed calibration of H_L and ρ_L and separate radiation conservation.

As a constrained Einstein control at g=1 fit a hidden constant-w component to both H_L and C at B=1. Its w is [(1−C)R−ρ_L]/[3(R−ρ_L)]. Evolve the two components independently to the same visible densities as in the tree. B merely indexes those densities. At E/p=.0092407184 for both calibrations the reference gives w=.3254364 and the comparison w=.3277997.

| f | Tree ratio | Inferred from rival at B=.5 | Inferred from rival at B=2 |
|---|---:|---:|---:|
| Reference | 115.237315 | 123.036611 | 116.490414 |
| 27/32 | 5.4 | 5.649661 | 5.441077 |

The reconstructed tree values agree within relative 10⁻²⁰ at all three probes. Every held-out constant-w result fails the relative 10⁻⁴ target. A one part per million positive H_L bias changes the inferred ratios by 2.02–2.56 parts per million at these samples. No uncertainty in the other inputs was included. A flexible equation of state can preserve this ratio over a restricted matched history. The ratio test adds no independent information once the full H_L(ρ_L) function has been fitted.

## Direct local test of the linear disturbance

In the left orthonormal frame normalize the four null rays k=u±e_z,u±e_x to unit energy and form

    A=[Ric(u+e_z,u+e_z)+Ric(u−e_z,u−e_z)
       −Ric(u+e_x,u+e_x)−Ric(u−e_x,u−e_x)]/2
     = Ric_zz−Ric_xx.

The opposite rays cancel dipole momentum. A solitary pair of forward rays can confuse momentum with shear. For a Fourier mode along z, in the [parent hub-flat gauge](../../LAW-0233/scalar.md) the spatial square-root perturbations are −P_L/y in x and −(P_L+d_L)/y in z. Shift perturbations enter their spatial diagonal only at higher order. The visible matter has no linear anisotropic stress. The left equation then gives **A=−d_L/y** to linear order, restoring a factor m² in physical units. The measured anisotropy has zero background and is invariant under common infinitesimal changes of slicing and frame about the comoving solution. In another gauge d_L must be replaced by the relative shear deformation. One can also subtract a measured visible stress quadrupole with the corresponding coupling.

Any collection of Einstein perfect components at rest on the background gives A=0 to first order, including components with entropy perturbations or velocity differences of first order. A nonzero reading thus rejects this restricted rival for any wavelength with excited relative strain. The aligned directions, initial beam data, local affine normalization and optical shear subtraction are resources. Local optical Ricci focusing differs from projected lensing shear. This is an ideal pointwise identity, conditional on preparing and resolving a nonzero mode. Free streaming or anisotropic stress could produce the same signal.

## Strongest rival and information cost

For any smooth finite retarded solution let the hidden Einstein source in curvature units be X=G_L−gT_L with constant g. Then ∇_L X=0 exactly by Bianchi and separate visible conservation including the apparatus. Perturb this full tensor including the connection variation in the conservation law. In the scalar sector two conservation equations leave pressure and shear closures to choose along with initial data. Taking the induced pressure and shear as functionals of the entire preparation matches the metric, all local focusing, the visible matter and every retarded wave number wherever that solution exists. Alternatively keep the hidden tree equations as auxiliary dynamics generating X, thereby carrying the same initial data and characteristic cones. This latter construction is a rewriting with the same predictive cost. It does not prove existence of an independent microscopic Einstein material confined to the left light cone. A single free shear value alone fits A at an event but is insufficient to guarantee the rest of the response.

A universal claim must restrict the rival's constitutive laws, energy conditions, preparation and allowed cones, or directly detect hidden currents. For a fixed preparation with identical records, extra samples cannot distinguish the unrestricted effective description. This comparison uses supplied proper-time, energy, beam geometry and wavelength standards. A matched fundamental metric is allowed. No count-law derivation or physical detector efficiency is assumed.

Run bash replay.sh with the study dependencies. The nine Z3 systems give seven unsat and two sat. SymPy checks mixed-index reconstruction and shear. Numerical comparisons use 70-digit mpmath arithmetic.
