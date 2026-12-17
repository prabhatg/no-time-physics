# Scalar reduction for the two radiation fields

[Action](../LAW-0230/gravity.md) · [Background equations](../LAW-0232/nonlinear.md) · [ADM implementation](scalar.py) · [Independent kinetic implementation](kinetic.py) · [Continuum bounds](certificate.md)

## Physical scope

Analytic derivation with numerical and algebraic checks. The metric variation itself has not been formalized. Signature −+++, hub proper time, M=m=1 with m²=s. The two outer metrics each carry one irrotational shift-symmetric scalar P(X) proportional to X² on the timelike branch. The conserved density normalization absorbs its constant. Use p=.0086543123993, r=1−2p, c=p/r. The spatially flat hub has scale B and rate H. Primes denote derivatives in ln B and dots in hub time. On the expanding solution the leaf quantities are

    a=B y,   n=y+y′,   w=n/y,   F=H/y,   l=nF,   ρ=e/y⁴,   e∝B⁻⁴
    x=3H²=c Σ(y³−1)=e/(p y²)+3y−3y²
    D=Ric_hub(u,u)=−3(Ḣ+H²)=x−R_hub/2,   C_leaf=R_leaf/(3F²)=2−2D/(x w).

Each leaf obeys the second equality for x. The load multiplier called F in the scripts is B⁻⁴, distinct from the proper rate F here. The exact reference has B=1 and y=(1,1.003), fixing e_L=p x and e_R=p y_R²[x+3y_R(y_R−1)]. The separate comparison family has e_L/e_R=5/27. Conserved radiation fixes each ratio along its own solution. There is no assumption of a common matter light cone away from proportionality.

## Real Fourier mode, k along z, q=k/B ≠ 0

Use both common scalar coordinate freedoms to set the hub spatial metric unperturbed (H>0). The remaining hub fields are fractional lapse α₀ and shift divergence b₀. On each leaf use spatial diagonal a² times exp(2P,2P,2P+2d), lapse n(1+α), shift divergence b=∂z Nᶻ. For the homogeneous scalar choose proper velocity v=1/a by a field normalization. Write δφ=v(U+ξ), P=Fξ, V=3P+d, W=[Ů+ξ̇−l(U+ξ)]/n and A=Ṗ−lα. Here Ů denotes the time derivative of U. Suppress a common positive Fourier normalization. The hub contribution is −r B³(3H²α₀²+2Hα₀b₀). Add the following per leaf.

    Einstein
    −p a³/n [3A²+2A(ḋ−b)+2l(3Ṗ+ḋ)V+3l²V²/2−3l²αV]
    +p n a k² P(P+2α)

    radiation
    n a³ρ/3 [6(W−α)²+(4W−3α)V+V²/2+4b(ξ+U)/n−2k²(ξ+U)²/a²]

    link
    −p n a³ [(Vα₀+V²/2)/n+
              (2P(α+P)+2(2P+d)(α+P+d/2))/y−3V(α+V/2)]
    +p a³ B²(b−b₀)²/[2(1+w)k²].

The extrinsic curvature combination is proportional to minus the sum of pair products of the three directional rates. The shift advection of the spatial perturbations cancels the bV term after spatial integration. The intrinsic term follows by integrating the transverse scale's second spatial derivative once. The X² action expands the fourth power of the proper velocity and adds the spatial gradient. The square root in the time-z block has trace equal to the square root of its matrix trace plus twice the square root of its determinant. This gives the relative shift square, while the determinant term in the action is pure hub volume. The first attempt dropped −3l²αV. Its spurious small speeds and the wrong signs from suppressing expansion derivatives are retained in [scan.log](scan.log).

[scalar.py](scalar.py) symmetrizes this 18-variable form. Eliminate the six lapse and shift variables by a Schur complement. The ξ̇ velocity block and cross velocities vanish. Its coupling to ξ is symmetric. Integrate by parts before eliminating ξ, retaining derivatives at **fixed comoving k**. For Q=(d_L/k²,d_R/k²,U_L,U_R) write the reduced action as

    L=Q̇ᵀK₄Q̇+2Q̇ᵀM₄Q+QᵀO₄Q
    K₄Q̈+(K̇₄+M₄−M₄ᵀ)Q̇+(Ṁ₄−O₄)Q=0.

The symmetric restoring matrix V₄=sym(Ṁ₄)−O₄ is diagnostic at finite q. Its sign alone cannot decide growth in this time-dependent system. The primary scan uses 72 decimal digits with centered log steps 10⁻¹⁸. Selected cases repeat with steps 10⁻¹⁴ and 10⁻²¹, the last at 90 digits. The arbitrary field rescaling changes eigenvalue magnitudes, preserving kinetic inertia.

## An all-wavelength kinetic test

Here is a shorter elimination that avoids differentiating a near-singular inverse. Divide by p B³. Shift α to α−ξ̇/n as new lapse, integrate remaining ξ̇ terms by parts, eliminate the two differences b−b₀, then use the coefficient of b₀ to solve for α₀. For the velocity Hessian set d=U=0 after these integrations. Write h=F times the new lapse, Z=y²(h−ξ/(2n)), L=ρ/(pF²)=3+9y(y−1)/x, Yᵢ=yᵢ², κ=3+2D/y. The remaining auxiliary matrix for (Z,ξ) is

    [ A−q²T    b−q²I ]      A=diag(w(2L−3))−3c y yᵀ
    [ b−q²I      C   ]      T=diag(2(1+w)/y),   b=diag(yL)
    K=diag(y²κ/w)+3c YYᵀ,   C=K/4+diag(y²L/(2w)).

Here b is a new diagonal matrix. The velocity terms to add are exactly

    Σ [2 y ḋ Z + Pᵤ(Ů²−2Ů n h/F)],     Pᵤ=2y³ρ/(p n).

For intermediate algebra see [aux.py](aux.py), [pencil.py](pencil.py) and [identity.py](identity.py), which compare the forms before the Z substitution. [kinetic.py](kinetic.py) uses the final expression and agrees with the direct ADM Hessian on all 63 probes in [scan.py](scan.py).

Count inertia before eliminating these four auxiliaries. The two (ḋ,Z) pairs furnish two positive and two negative directions by completing the cross terms into shifted ḋ. Completing the two positive Ů squares then leaves C−diag(Pᵤ/(4F²))=K/4. Thus there are six positive and two negative directions when K>0. The auxiliary block has C>0 and Schur complement −S where

    S(q)=S₀+q²S₁+q⁴ C⁻¹
    S₀=b C⁻¹ b−A,      S₁=T−b C⁻¹−C⁻¹ b.

Subtracting inertias gives four positive reduced velocities exactly when S>0, away from singularities. A negative determinant of S₀ thus implies one negative reduced direction at sufficiently small nonzero q. At a zero of det S the algebraic elimination fails. This does not classify the physical continuation across that pole. No claim is made that the q=0 gauge is valid or that a superhorizon sign change is a propagating ultraviolet ghost.

## Independent principal symbol

The two fluid squares have speeds² w²/3 in hub units. For gravity the symmetric generalized eigenproblem is Gv=cₛ² Kv with

    Gᵢⱼ=δᵢⱼ yᵢ² wᵢ [3−(4x−2D/wᵢ)/(3yᵢ)]
         +c YᵢYⱼ (2wᵢ+2wⱼ−1).

A trace derivation helps explain why dropping background derivatives fails. Choose symmetric frames with leaf square root S having eigenvalues α=1/n, β=1/y repeated three times (α here is unrelated to the lapse perturbation). The difference of the two torsion-free spin connections vanishes on the background since ȧ/n=Ḃ. Its trace vanishes on shell. Indeed the antisymmetric covariant derivative of the hub coframe in the leaf connection is the connection difference wedged with that coframe. Contract once with the inverse leaf frame. The left side gives div S−d tr S=0 by the leaf link Bianchi equation. On the right the contraction against the symmetric square root vanishes by antisymmetry, leaving the trace times the invertible hub frame. Contracting the curvature difference twice in the leaf frame therefore leaves only a quadratic connection difference. To first order the leaf scalar is the hub curvature contracted with two S factors. At an isotropic background its variation is the variation of

    R_leaf=β²R_hub−2β(α−β)D

with δβ the mean spatial variation. The longitudinal symbol of the relative frame perturbation is a Hessian. At leading derivative order the Einstein symbol annihilates relative pure coordinate shifts, and symmetry of the relative frame plus the scalar divergence equation selects a gradient. Normalize its amplitude π so δα=−α²ω²π and 3δβ=β²q²π, with the common metric parts subleading. Thus δn=ω²π and the mean δy=−q²π/3. The traceless matter drops out. The leaf equation gives δR_leaf=3(δα+3δβ). Vary the hub sources c Σ(y³+3ny²−4) and c Σ(y³−1)−R_hub/2 to obtain

    δR_hub=c Σ Y [3ω²−(1+2w)q²]π
    δD=c Σ Y [−3ω²/2+(w−1/2)q²]π.

Substitution and row multiplication by y²/(αβ) give the stated pencil. An additional check uses the full reduced action. In coordinates e=d/k² and U−B²y²e/(2H), the leading K₄ and V₄/q² are block diagonal with gravity blocks p B⁷ diag(y) (K or G) diag(y)/4 and matter blocks p B³ diag(Pᵤ) times 1 or w²/3. The antisymmetric single derivative divided by q vanishes in this limit. [limit.py](limit.py) tests both full matrices, [scan.py](scan.py) their gravity Schur complements. Convergence at q=10⁵ is a formal consistency check, well beyond a demonstrated effective theory. A related perturbative gradient issue in other bimetric branches is discussed by [Comelli et al.](https://arxiv.org/abs/1403.5679).

## Flat endpoint

At zero loading the expanding scalar gauge degenerates. Expand the action at equal flat metrics instead. The two link quadratics are the Fierz–Pauli contraction of the two differences with coefficient p in units of m². For any component write L=h+r e+o, R=h+r e−o, hub=h−(1−r)e. The Einstein form has weights 1,r(1−r),1−r and the link form 0,1−r,1−r. Polarization gives the same decomposition for trace subtraction. [Lean](Star.lean) checks these identities and squared masses 0,1/r,1, the flat vector frequency relation and the scalar principal limit K=G=3I+3c 11ᵀ. The expansion of the action and gauge counting are analytic inputs. There are no finite-density fluid modes asserted at vacuum. X² loses its quadratic kinetic term at X=0.
