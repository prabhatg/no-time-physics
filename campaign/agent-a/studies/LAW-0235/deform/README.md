# A quartic link repairs the radial equation and exposes a new instability test

[Plan](plan.md) · [Follow-up](followup.md) · [Radial checks](radial.py) · [Arb and Z3 output](radial.log) · [Radiation](cosmo.log) · [Gradient](gradient.log)

**Independent alternative.** One extra coupling produces a regular screened profile in the reduced weak spherical equations. At the old radiation peak loading it lowers C_L from 1.138 to .772. In vacuum the same link induces radial and angular scalar gradient terms of opposite sign in a high-density weak expansion. A radial force fit would therefore be inadequate evidence for this replacement. I do not assume this term in any calculation for the original model.

## Why this link?

Keep the [three-metric tree](../../LAW-0230/gravity.md), positive kinetic shares p,r=1−2p,p and s=m². Use units m=1 and density units M²m². Make the same change on each pair,

    U = tr S−3−det S−k det(S−I),     k=−κ.

The added term is a linear combination of the elementary symmetric polynomials with alternating signs. Thus the potential remains in the [pairwise tree class](https://arxiv.org/abs/1709.05128) used to avoid the extra Boulware–Deser degree of freedom. This property supplies no positivity guarantee for the remaining modes. The deformation begins at fourth order in a perturbation of S around I. In particular the vacuum, masses, cubic action there and the nilpotent co-directed beams are unchanged. The elementary-symmetric basis in S−I has one free direction when everything through degree three is held fixed. No matter coupling is adjusted.

For eigenvalue j and the three other eigenvalues a,b,d, direct variation of the volume times U gives

    V_g,j = a+b+d−3+k(a−1)(b−1)(d−1),
    V_C,j = 1/(abd)−1−k(1−1/a)(1−1/b)(1−1/d).

The mixed field equations are G_g+V_g=T_g/p and G_C+c ΣV_C=0, c=p/r. At the [regular center](../../LAW-0232/compact.md), define J=1+k(b−1)², W=1+k(a−1)(b−1) with lapse and spatial eigenvalues a,b. In the parent's expansion the new divergence equation is J[2u+A(a−b)]+W(4v−2w)=0. Substitution into the center curvatures gives

    R_g+2D_g=b²(R_C+2D_C)+2(J/W)(D_g−abD_C).

Here D is Ricci along the unit static observer. This requires W≠0. For a weak supported source much denser than the interaction scale, finite hub curvatures, finite link eigenvalues and negligible pressure, R_g and 2D_g both tend to ρ/p in relative units. Thus J/W must tend to two. With a→1 and b decreasing from unity one needs k>1 to reach a strictly positive finite root. k=4 predicts b→1/2. The competing algebraic root 3/2 is on the other side of the vacuum. A central condition alone does not select a radial branch.

## Spherical constraints in the weak limit

Reset notation. Write the leaf line element as −Q²dt²+drᵢ²/Y²+rᵢ²dΩ² and use q,X,z in place of Q,Y,rᵢ at the common hub. For one link let b=z/rᵢ, a=q/Q, h=z′Y/X, prime here denoting d/drᵢ. The radial divergence of V_g gives, exactly for z′ positive,

    J [q_z/Q−(Y/X)Q′/Q] + (2W/rᵢ)(1−Y/X) = 0.

[SymPy](radial.py) checks this identity before division. Expand Q,q,Y,X around one to first order in weak potentials ε, retaining b and z′ without expansion. For fixed dimensionless T=2M_body(<r_L)/r_L³ take both mass potentials and the squared radius in m units small. Keep a nonrelativistic body only on L, no hub or R material, no large external tidal fields. A uniform core gives T=ρ/(3p), and T∝r_L⁻³ outside. More generally 2M_body=∫ρ r_L² dr_L/p. Pressure enters the force equation at relative O(ε) if P/ρ=O(ε). The potential equations are the first terms of a pointwise expansion, with relative O(ε) errors on their natural weak scale at fixed T and regular derivatives. No claim of uniform accuracy through cancellations is used.

Define Y=1−Mᵢ/rᵢ, X=1−M_C/z at this order, u=b_L and v=b_R. Use the two integrated time equations with zero central mass constants. At leading order h=z′ inside the interaction. The resulting density primitives and radial equations are

    A(b)=b−1+k(b−1)³/3,      L(b)=[1−b³−k(b−1)³]/(3b³),
    H=c ΣL(b),       P=c Σ(1/b²−1),       Zᵢ=Tᵢ+A(bᵢ),      T_R=0,
    2Mᵢ/rᵢ³=Zᵢ,      2M_C/z³=H,
    2Q′/rᵢ=Zᵢ−2(bᵢ−1),     2q_z/z=H−P.

H and P here are auxiliary radial functions. The code checks the time primitives by differentiation. Inserting the accelerations into the link constraint gives

    Fᵢ=Jᵢ[bᵢ(H−P)−Zᵢ+2(bᵢ−1)]+2(Zᵢ−bᵢ²H)=0.

Thus F_L=f(u,v)+(1−k(1−u)²)T, F_R=g(u,v). At small T, 1−u=(1+c)T/[3(1+2c)] and 1−v=−cT/[3(1+2c)] to first order. The local force-potential slip γ_loc=(1−Y)/(r_L Q′)=Z_L/[Z_L+2(1−u)] approaches (2+p)/(4−p) there.

### Continuation certificate

[Arb](radial.py) uses 128-bit balls covering u in [.5,1] by 128 closed boxes, with v in [.99,1.05]. It verifies g(u,.99)<0<g(u,1.05), g_v>0, g_u>0 and f_u−f_v g_u/g_v>0 throughout, for k=0 and k=4. Thus v(u) exists, is unique in the box and decreases with u. Since f(1,1)=0, the numerator −f grows strictly as u decreases. At k=4 the denominator 1−4(1−u)² decreases to zero. The connected leading profile covers every T≥0 with no finite fold in this domain. For k=0 the same box covers only T≤1.51308.

In a nonincreasing mean density profile u increases outward and v decreases outward. Both dz/dr_L and d(z/v)/dr_L are then positive. The center has constant limiting ratios for a uniform core. A smooth edge can be used to avoid jumps of radial derivatives at an ideal density step. This proves monotonicity of the reduced coordinate maps. It does not solve the lapse boundary value problem. In particular the dilute end needs an overlap r_L≪1 in m units before matching to a massive outer or cosmological solution.

| u | v | T for k=4 | γ_loc |
|---|---:|---:|---:|
| .90 | 1.00105 | .32078 | .52318 |
| .75 | 1.00376 | 1.11375 | .62768 |
| .55 | 1.01408 | 9.20711 | .90562 |
| .501 | 1.02006 | 501.69 | .99801 |
| .500001 | 1.02021 | 502503 | .99999801 |

Z3 checks 0≤1−γ_loc≤1/T for positive T on this branch. γ_loc is a local ratio. An actual delay requires trajectory integration and a force calibration. When 1/T≪ε the omitted relative lapse and pressure terms can dominate the predicted departure of u from .5. The leading result cannot certify solar precision.

## A problem with angular disturbances

[Exploratory test](gradient.py) motivated by [Koyama, Niz and Tasinato](https://arxiv.org/abs/1305.0279). Work first at weak potential, then deep in the screened exterior with T≫1 and no local material stress. A longitudinal static spatial map in locally Cartesian leaf coordinates has hub coordinates zᵢ=xᵢ+∂ᵢπ. For positive map Jacobian, the flat spatial square root is I+∂∂π. The reduced branch has b−1=−d, d→.5, and r b′=O(1/T). Thus the background displacement Hessian is −dI+O(1/T). In the flat static limit the added interaction vanishes because the time eigenvalue is one. To first order in the weak potentials, its only term is proportional to

    k (Φ_C(z)−Φ_L(x)) det(∂∂π),     Φ_L=Q−1,  Φ_C=q−1.

The sign follows from the minus sign of the potential in the action. Vary π by χ. The determinant at quadratic order contributes −d e₂(∂∂χ). For compactly supported χ, two integrations by parts give

    ∫ Φ e₂(∂∂χ) = (1/2) ∫ [∂ᵢ∂ⱼΦ−δᵢⱼΔΦ] ∂ᵢχ ∂ⱼχ.

The symbolic test checks both the determinant and variational identity. The leading term from the L lapse is therefore k d/2 times the Newtonian tidal matrix. For Φ_L≈−M_body/r_L its eigenvalues are proportional to (−2,1,1) M_body/r_L³. These grow as T with opposite radial and angular signs. The backreacting hub background has bounded curvature at u=.5 in the above profile. The base trace term couples linearly to the spatial Hessian at first order in L metric perturbations, so contributes no competing quadratic static variation at that order.

This is an adverse test of the leading static scalar action. With regular, order-one kinetic and metric-mixing corrections, opposite gradient signs cannot both be healthy at large T. It is not a full constrained mode proof. One must bound the response after lapse, shift and dynamical hub elimination, check kinetic and characteristic signs, and show wavelengths with r_L⁻¹≪k_phys below the local cutoff exist. A time-dependent relative map could change this conclusion. No screened solution is accepted here.

## Cost in cosmology

On the expanding branch use the [parent notation](../../LAW-0232/nonlinear.md). The time equations become

    x=c Σ[y³−1+k(y−1)³],
    x=e/(p y²)+3y−3y²−k(y−1)³/y.

The Bianchi factor 1+k(1/y−1)² is positive. The lapse relation n=y+y′ remains. At fixed p and fraction the new terms start at cubic order in E. In fact the cubic correction to x cancels. With δᵢ=yᵢ−1 and Δ denoting the change from the old law, Δx=−3Δyᵢ−kδᵢ³+O(E⁴), while Δx=cΣ(3Δyᵢ+kδᵢ³)+O(E⁴). Thus (1+2c)Δx=O(E⁴) and the change in C_L starts at order E³. This preserves the low-load trace prediction but can alter the transient.

| Parent E/p | k=0 C_L | k=4 C_L | k=4 C_R |
|---|---:|---:|---:|
| .0092407184 | .02348567 | .02348443 | −.00023165 |
| 1 | .80496 | .72962 | −.16025 |
| 10.36560 | 1.13771 | .77159 | −1.33169 |

[The numerical check](cosmo.py) differentiates both equations and verifies both traces and the hub trace to absolute residual below 10⁻⁴⁸. At the old peak loading the positive-pressure exclusion C_L>1 no longer applies. No claim is made about the new global peak. The unchanged matter action retains its bare counterflow properties. The coupled perturbations, old stability boundaries and cancellation wavelength require rederivation. Both local and cosmological calculations use metric durations and distances. A fundamental metric producing the same records remains allowed.

Run **bash replay.sh** with the parent environment. The local bounds concern only the displayed weak equations. Radial and gradient checks use six unsat Z3 systems plus one more unsat tidal-sign check and one sat control.
