# LAW-0187 · center fields, stress and curvature

**The extra center variables preserve the charge Ward identity. A regular local classical stress with the usual off-shell Ward identity and a nonzero one-particle charge fails a stronger test.** The obstruction already occurs in the four-scalar coefficient. A free auxiliary tensor does recover positive physical shear weights, at the cost of extra states and the same supplied fine grid as the photon.

Run `bash replay.sh` with Lean 4.19 and the parent Python dependencies. The local [plan](protocol.md) preceded numerical scoring. The stronger off-shell argument, exact rational witness, distinct-flavor crossing and #409 source profiles are follow-ups. [Lean](Refinement.lean) verifies cleared polynomial identities and [Z3](checks.py) tests real algebraic implications, including a zero-overlap control. The field-theory assumptions and spectral interpretation below are analytical. No measured gravitational backreaction, fitted velocities, value of G or cosmological tracking is claimed.

## Current of the actual center action

Use the LAW-0186 positive face action, h=.25, m=.1, coarse unit spacing, link angles on the half grid, β=2 and time last. Each nonempty subset S of the four axes has weight w=2^|S|/81. A center χ couples to every corner through an average of squared differences over the shortest routes. Its classical equation gives the mean of the transported corners. Its Gaussian integral gives the same effective vertex with the normalized center measure. The empty subset cancels. For one flavor the inverse at unit links is

    K(p) = m²+6h(1−Π fᵢ),   fᵢ=(2+cos pᵢ)/3.

The two flavors of the parent comparison are independent copies coupled to the same connection. The same-flavor experiment already tests the common stress.

Take scalar a incoming, b outgoing. There are 16 fine transfers P=b−a+2πn, n∈{0,1}⁴. Define q=2 sin(P/4), in link-angle units. For S, let sᵢ=±1 on active axes and zero otherwise. The corner is s/2 relative to the center. Let yⱼ be the midpoint of step j along the ordered center-to-corner route, measured from that center. M_S(a)=Π_{i∈S} cos(aᵢ/2). Differentiating the eliminated center action gives

    Jⱼ(P) = −6ih Σ_S w (−1)^(n·S)
             ⟨ sⱼ exp(iP·yⱼ) [M_S(b) exp(ia·s/2) − M_S(a) exp(−ib·s/2)] ⟩.

The mean is over signs and orders within the face. Summing qⱼ along a path telescopes its endpoints. This gives q·J(P)=K(b)−K(a) on **each** band. [vertices.py](vertices.py) enumerates 632 routes and checks the differentiated expression against independent cosine and sine link perturbations. All absolute errors are below 10⁻⁹. Complex energies enter by analytic continuation of the bilinear, without conjugating the continued energy.

For a coarse stress trial take Q=2 sin((b−a)/2) and cᵢ=cos(Pᵢ/4). Linearly interpolate a coarse gauge parameter to the fine sites. Its alias coefficients are Πcᵢ². Pull the current back using

    jᵢ = Σ_n A_ni Jᵢ(P),    A_ni = (−1)^nᵢ cᵢ Π_{l≠i} c_l²/2.

Indeed QᵢA_ni=qᵢΠc_l² componentwise and the site coefficients sum to one. The symmetric free source T=j⊗j/(2h)−I[K(a)+K(b)]/2 thus satisfies

    (QT)ⱼ = K(b)[jⱼ/(2h)−Qⱼ/2] − K(a)[jⱼ/(2h)+Qⱼ/2].

The soft j is ∂K. This construction checks the charge normalization, the lattice divergence and its on-shell zero before coupling to an interacting stress.

## A stronger obstruction using one symmetry orbit

Assume a translation-invariant local classical stress whose divergence equals a sum of the equations of motion multiplied by regular local coefficients, allowing finite shifts of the factors. Require the total stress to be symmetric, or symmetric at zero transfer, and to have the ordinary linear momentum derivative at small transfer. Assume a regular expansion through fourth order about the trivial configuration. Use a charge-conjugation-even, flavor-singlet stress, as obtained by averaging a universal stress under the internal symmetries. A nonzero soft energy overlap near rest is essential. These assumptions specify the Ward identity being tested.

1. Set the center equations exactly to zero by substitution. The center solution is finite-range. At quadratic order between scalar waves the characteristic coefficients C,D multiplying the equations obey QT=K(b)C−K(a)D. At a=b first use off-shell momenta to infer C=D and then continuity. Differentiate with respect to b at equal on-shell momenta. This fixes Tᵢⱼ=vᵢCⱼ where v=∂K. Symmetry implies C is parallel to v. The nonzero time derivative of the mass shell fixes the direction even when a spatial component vanishes.
2. Take the four spatial momenta in units of r

       a=(2,0,1),  b=(0,2,1),  c=(2,1,0),  d=(0,1,2).

   Set p₀=iE on every leg with cosh E=(3+m²/(2h))/Π_spatial fᵢ−2. Ordinary momentum and energy are conserved. All legs are spatial permutations, so the scalar multiplying v is identical on all four. In units v/(2h) the incoming minus outgoing defect is (0,D,−D,0) with

       D = (151/150)[sin(2r)/f(2r)−2 sin(r)/f(r)].

   For 0<r<π/2 the remaining numerator after positive factors is c(2+c)−(1+2c²)=−(1−c)² with c=cos r here. Thus D is nonzero of fifth order. A momentum-dependent scalar normalization, transverse trace improvement or extra center contact cannot change this orbit test.
3. Extract the multilinear coefficient of φ_a φ_b φ̄_c φ̄_d in the local Ward identity. Complexifying the polynomial identity permits independent amplitudes. Set the photon to its solution through second order in the scalar waves. All the internal pair transfers are nonzero, have zero energy transfer and invertible transverse kernels. The photon equation vanishes through degree two. Its remaining degree-four term cannot enter because its characteristic is C-odd and has no constant part. Scalar linear equations vanish by the external mass shell. Corrections to scalar characteristics therefore drop out at degree four.
4. The divergence at this coefficient has zero total transfer. On the other side only the linear scalar characteristics times the cubic scalar equations survive. Substitution of the photon solution gives the derivative of the quartic exchange functional −J·D_ph·J/2. Differentiating with respect to any one of the four amplitudes leaves the **same** multilinear coefficient M. Conservation consequently requires

       [C(a)+C(b)−C(c)−C(d)] M = 0.

   This is a classical coefficient test, independent of an assumption about physical asymptotic states. A scattering interpretation would additionally need those states, control of massless dressing and additive charges.

For a→c, b→d the amputated exchange kernel in our common sign convention is Σ_n J(a,c;P)·J(b,d;−P)/(16β q²). The 16 is the fine-to-coarse site ratio. Using +2πn for both calls requires the midpoint sign (−1)^nᵢ on the second link. Longitudinal weights cancel by both current identities. Add c↔d for identical bosons. Crossing the second particle gives a neutral pair. Distinct flavors have only the t diagram.

| r | Identical sum | Distinct neutral t | Same-flavor neutral t+s | D |
|---|---:|---:|---:|---:|
| π/4 | −.27057289 | .21523440 | .21957104 | −.06767140 |
| π/8 | −.29825180 | .23877735 | .22735370 | −.00169206 |
| π/16 | −.36289338 | .28776314 | .27785359 | −.00004992 |
| π/32 | −.62433493 | .48395379 | .47888098 | −.00000154 |

[exact.py](exact.py) independently sums rational expressions at r=4 atan(11/60), where cos(r/4)=60/61. Conditional on a fixed axis j in a permutation, a particular subset B of preceding axes occurs with probability |B|!(3−|B|)!/24. Sum active or inactive spectators independently. In the first term of the vertex a preceding i supplies 1+2 cos²(bᵢ/2), a following i supplies 1+2(−1)^nᵢ cos(aᵢ/2)cos(bᵢ/2). Exchange a,b in the other term. Time factors reduce to (cosh E+1)/2 or a common i sinh E/2 in both temporal currents whose product is rational. The [exact fractions](exact.log) give M≈−.2750598620 and D≈−.0435613424. All 32 diagram-band values agree with route enumeration to 10⁻¹².

Along this open ray the same-sign exchange is real analytic for r>0 up to π/2, so it cannot vanish on a whole neighborhood of rest. The nonzero soft overlap forces a contradiction there. Nonlocal or singular currents, different field content, deformed conservation, and symmetries of a continuum limit lie outside this proof. It does not exclude a purely quantum realization lacking this classical Ward identity.

## A positive physical shear control with auxiliaries

Use an independent real staggered metric h on the half grid. The complementary variables beyond the coarse source are extra dynamical states. In coarse distance units put P=p+2πn, k=4 sin(P/4), Q=2 sin(p/2) and C=diag((−1)^nᵢ cos(Pᵢ/4)). For each band use the usual quadratic Fierz–Pauli form

    F = k² [tr(h²)−tr(h)²] − 2 |hk|² + 2 tr(h) k·hk.

Take B F/8 with the fine volume factor 1/16, B>0 supplied. The displayed real-mode notation pairs Fourier modes by conjugation. Restrict the metric by H(p)=Σ_n C h(P) C. This is the symmetric average of each staggered component about its coarse location, one half-link average per tensor index. Because Ck=Q, the fine transformation δh=k⊗u+u⊗k induces a coarse one with parameter Σ Cu. The adjoint lifts a coarse conserved source T to S=CTC and k·S=0. [tensor.py](tensor.py) checks invariance and restriction at 24 generic momenta on all bands.

For normalized spatial shear S₀ at fixed p let P_T project transverse to the spatial fine k. Each spatial alias has squared weight

    z = || P_T C S₀ C P_T − P_T tr(P_T C S₀ C)/2 ||².

For x=|k_spatial|² the two temporal aliases give the covariance z exp(−E|t|)/(4 sinh(E/2)) plus period images, E=4 asinh(√x/4). This follows by Fourier transforming the fine reciprocal symbol and taking even lags. All z are nonnegative. We check the temporal transform and the reflected Hankel matrix at period 12. The old improved one-tensor corner inverse 12−x₀/3 gave first lag −.0026019100. Both restricted polarizations now give **+.0020827911** with unit propagator numerator. At that corner all eight spatial branches are degenerate. This tests physical free TT modes only. The trace problem, constraints of a nonlinear metric and the interacting matter obstruction remain. LAW-0186's exclusion assumed a single coarse nearest-time tensor and both quartic cancellations. Here auxiliaries are retained and the quartic error is only reduced.

The fine photon and shear have identical free light energies by construction. For neutral distinct-flavor pairs we minimize E_scalar(k)+E_scalar(p−k) over the full spatial box and subtract the squared rest gap before taking a speed ratio. Compare the same physical momenta p=2π ray/16 while changing L.

| Ray | Shear and light E/norm(p) | Scalar | Pair L=16 | Pair L=32,64 | Lowest other shear E |
|---|---:|---:|---:|---:|---:|
| 100 | .996803 | 1.000020 | 1.274290 | 1.000009 | 3.51186 |
| 110 | .995224 | 1.000101 | 1.227137 | 1.000017 | 3.52549 |
| 123 | .968264 | 1.002397 | 1.035593 | 1.000237 | 3.47301 |
| 220 | .981395 | 1.001020 | 1.000101 | 1.000101 | 3.52549 |

The L=16 grid cannot halve an odd Fourier index. This can imitate a speed change. Even at fixed volume the 123 ray misses a 1% comparison. The free result supplies no interacting shear measurement, since the conserved interacting source failed.

## Vacuum, lapse and a face-sourced curvature trial

### Absolute normalization

At fixed coarse volume V, adding cV shifts f=−log Z/V by c and changes no normalized observable. With a variable metric and ordinary volume coupling c√g it shifts the cosmological term by c/B. A strictly fixed-volume prescription is insensitive. A common subtraction leaves any domain difference unchanged. A bare varying source cI violates the linear identity and requires wall or support stress.

For the free kernel add H:T/2. At static p=.15(1,2,3,0) and B=1 in reporting units, solve h=−2[S−I tr(S)/2]/k² on each alias and restrict. The lapse H₀₀/2 and coarse curvature Q²tr(H)−Q·HQ are

| Unit source | Lapse | Coarse curvature |
|---|---:|---:|
| T₀₀ only | −1.74318281 | .98362550 |
| Supported vacuum I−QQᵀ/Q² | +1.58194764 | 2.98450546 |

The two sources have the same time component. Uniform zero momentum has no periodic inverse. Even the choice of center integration measure changes the additive convention.

### Explicit source weights

[source.py](source.py) uses two flavors on 2⁴ coarse cells. It keeps one fluctuating fine link at the origin with Haar angle θ, Wilson action 6β(1−cos θ), and integrates the scalars exactly. The other links are unity. Average the four possible axes after integration. This restricted ensemble tests a source prescription, separate from the larger dynamical runs.

For a given link, write H=Σ D_S, D_empty=m²I and D_S=6h w_S(I−M_S†M_S) with M_S the transported corner average. For an incident center, only the routes ending on the origin with that link last change. The affected matrix element picks up the factor 1+(exp(−iθ)−1)/|S|. Use det(H)⁻² in the angular weight. The normalized action fractions per flavor are d_S=⟨tr(D_S H⁻¹)⟩/V. These are derivatives for independently scaling the face and mass coefficients with normalized center Gaussian measures. They sum to one. The mass derivative and common shift +.125 are checked, along with 96 versus 160 quadrature nodes.

Using d²χ/π alone adds one per nonempty S to the face actions, requiring division by 16 to normalize the profile. It shifts f by 2Σ_nonempty log(6h w_S), from .03031731 to −75.27778453 in this restricted integral, leaving the normalized field records unchanged. This large offset illustrates why an absolute gravitational source requires a measure rule. Neither number is a cosmological prediction.

### #409 comparison against 4π

[curvature.py](curvature.py) regenerates 24 n=2048 four-dimensional Poisson diamonds using the shared LAW-0185 sampler. For retention e=1/16, let F_j be the mean of (1,−9,16,−8,0,…) at a binomial(j,e) interval count. With A=4√(2π/(3ne))/√6 the geometric score is A(eN−e²Σ F_j). Differentiating retention e(1+bw)⁴ at fixed A gives

    4A [eΣw − e²Σ_pairs ((w_a+w_b) F_j + Σ_interior w (F_j−F_{j−1}))].

The site probe w=t² uses time relative to the diamond midpoint. Its shape is supplied. To try the centers as sources, deposit the same probe at every incident face center, averaged over orientations at its site, using the normalized action fractions above. Equivalently, specify this deposited profile as the perturbation of the thinning rate. Continue the polynomial through the boundary. Active time axes shift t by ±a/2. Thus the new profile is exactly t²+δ, δ=(a²/4)Σ d_S 1_{time∈S}. This is an explicit translation from Euclidean density to a prescribed conformal source. No dynamics identifies this prescription uniquely.

Identify a first with the unthinned spacing (2π/(3n))^(1/4)=.17882662. The flat score is 9.29856±.11309. The uniform profile derivative 24.45456±.99559 probes the joint, whose continuum derivative is 8π. The original shape vanishes at the joint. Hence the shifted target is 4π+8πδ.

| Source | Time fraction | Slope ± SE | Target |
|---|---:|---:|---:|
| Site | 0 | 2.46156 ± .16450 | 12.56637 |
| Incidence weights | .666667 | 2.59190 ± .16861 | 12.70032 |
| Free normalized | .661491 | 2.59088 ± .16858 | 12.69928 |
| Conditional normalized | .663794 | 2.59133 ± .16859 | 12.69975 |
| Conditional raw | .541487 | 2.56742 ± .16783 | 12.67517 |

Choosing the retained spacing 2a gives 2.98067±.18125 against 13.09987 in the conditional normalized case. Subtracting δ times each sample's uniform slope returns **2.46156±.16450 against 4π** for every prescription, including 2a. The apparent increase lies entirely in the joint. The density bias remains. This is a sourced profile test with an external map. The geometry does not respond dynamically.

**Time** enters through a chosen transfer axis, a fixed period and the externally timed diamond perturbation. No autonomous elapsed time is derived here. **Distance** enters through coarse and fine spacings, incidence, fixed density and the map of the two geometries. Records distinguish mode weights and thresholds without selecting a unique physical length. A fundamental metric reproducing the same records remains allowed.
