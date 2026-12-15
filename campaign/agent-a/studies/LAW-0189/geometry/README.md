# LAW-0189 · can one redshift calibrate the moving pair and light?

**The proposed identification fails at finite momentum.** On L=8, the equal-sharing pair exceeds the free photon speed at the constituent momentum by 1.28% on 100 and 2.00% on 110. In a uniform lapse their logarithmic responses also differ. For a varying lapse there is a more fundamental ambiguity. Two local actions agree on **every flat and constant-lapse record** but give different neutral-pair responses at finite coupling. This is a test with an external metric. No interacting gravitational field equation or asymptotic speed measurement follows.

[Design](protocol.md) · [local hash](freeze.sha256) · [fixed-momentum calculation](wave.py) · [equal-leg comparison](equal.log) · [finite-coupling test](conditional.log). The design preceded these scores. The equal-leg rows were added to match the parent's constituent comparison. No external registration or fitted velocity.

## A positive static extension and its rival

Take the LAW-0187 action with two complex unit-charge flavors, mass parameter m=.1, hopping h=.25 and compact half-grid Wilson links. On a periodic box with unit coarse spacing impose the time-independent metric ds²=N(x)²dt²+dx². N is dimensionless. Positive N near one is sufficient. The following prescriptions are additional input.

* Multiply each site's mass term by N. At each face center f set qᵢ=2/3 on spatial axes, q₀=2/(3N_f²) for time. For a nonempty set S of active axes take w_f=6h N_f Π_{i in S}qᵢ Π_{i outside S}(1−qᵢ).
* Keep the average of squared corner-to-center differences over all corners and shortest half-step routes. Integrate each center with normalized complex Gaussian measure w_f d²χ/π per flavor. The effective quadratic contribution per flavor is w_f [mean |φ|²−|mean(Uφ)|²]. At N=1 this gives exactly the original w_f=6h 2^|S|/81. The first fractional derivatives of the weights are 5 on spatial faces and −1 on time-active faces.
* Weight fine electric plaquettes by β/N and magnetic plaquettes by βN at their respective centers. The leading scalar coefficients are hN and h/N in space and time, with the same lapse factors in the Maxwell terms. This follows from the small-momentum expansions and motivates the extension.
* Compare ξ=0 with the site insertion −2ξ ΔN |φ|² per flavor, where Δ is the unit nearest-neighbor spatial Laplacian. This discretizes the static density N times scalar curvature. It vanishes for every constant N, with no change of any flat coupling. The test uses ξ=1/6 in the **bare** action. With kinetic normalization h this is ξ/h in a canonical scalar action. It is simply a rival, without a claim of conformal coupling.

The time reflection split of the parent still works. The weights are real, positive and equal on reflected half slabs when N>√(2/3). The site masses remain positive in the infinitesimal tests. The slice term introduced by ξ does not cross the reflection plane. This is a positive transfer argument for static inputs. It supplies neither full diffeomorphism invariance nor the conserved symmetric interacting stress that failed the LAW-0187 four-wave test.

## Uniform lapse and pair clock

Define xᵢ=4 sin²(kᵢ/2), B(k)=Π_spatial (1−xᵢ/6), D=m²+6h(1−B), z=D/(hB). The free scalar inverse is ND+(hB/N)4 sin²(p₀/2). Thus the single scalar and fine-grid light energies in coarse coordinate time are

    E(k,N) = 2 asinh(N√z/2)
    Eγ(k,N) = 4 asinh(N ||sin(k/4)||).

Their logarithmic derivatives with respect to N are 2 tanh(E/2)/E and 4 tanh(Eγ/4)/Eγ. The co-moving distinct-flavor pair has E_P=2E(k) at total momentum 2k. Its derivative becomes 4 tanh(E_P/4)/E_P, the same **function of energy** as light. This is a factor-of-two identity, independent of a binding mechanism. The energies themselves differ.

Use v_P=√(E_P²−E₀²)/(2||k||), E₀=2E(0), and v_γ=Eγ(k)/||k||. Both speeds divide by the same clock calibration if E₀ is used as a local time standard. That leaves their ratio unchanged. In particular, the squared-speed slope uses both redshifts

    d ln v_P / d ln N = (E_P² r_P − E₀² r₀)/(E_P²−E₀²),

where r denotes the corresponding logarithmic energy derivative. At unit lapse E₀=.39933632 and r₀=.99669091. [equal.py](equal.py) checks analytic formulas against central differences and enumerates all two-body momenta.

| L | Leg ray | Equal pair / minimum energy | v_P / v_γ(k) | v_P / v_γ(2k) | d ln v_P / d ln N | d ln v_γ(k) / d ln N |
|---:|---|---:|---:|---:|---:|---:|
| 4 | 100 | 1.11167 | 1.04780 | 1.18996 | .83081 | .95586 |
| 4 | 110 | 1.09248 | 1.08198 | 1.27119 | .71723 | .91929 |
| 6 | 100 | 1 | 1.02249 | 1.08797 | .91199 | .97871 |
| 6 | 110 | 1 | 1.03607 | 1.12755 | .84444 | .95929 |
| 8 | 100 | 1 | 1.01280 | 1.05028 | .94554 | .98766 |
| 8 | 110 | 1 | 1.02000 | 1.07373 | .90274 | .97596 |
| 16 | 110 | 1 | 1.00490 | 1.01906 | .96875 | .99368 |

Here k=2π ray/L. At L=4 a lower unbound threshold already exists at the same total momentum. Comparing an equal-sharing operator to an unprojected minimum can simulate an energy excess. The free ratios approach unity in the small-momentum test. More precisely, at fixed bare mass and N=1, the equal-sharing gap-subtracted limit is √[(151/150)E(0)/sinh E(0)]=1.00000439. Its lapse slope tends to 1+[1/E(0)−coth E(0)] tanh(E(0)/2)=.993395, while light gives one. A further small-mass limit removes this lattice artifact. None of these ratios is by itself a causal front speed.

## Nonuniform probe at fixed **total** momentum

Use O(x)=φ₁*(x)φ₂(x), the local neutral operator. Translate both fields together. In a background connection its correlator is |G(x,y)|² with G the single-flavor inverse. A weak static lapse N=1+ε cos(2P·x) couples P to −P. Let C_{b,a}(t) Fourier transform the sink at b and source at a using exp(−ib·x+ia·y). Test

    R(t) = ∂ C_{−P,P}(t) / C_{P,P}(t) at ε=0.

Here ∂ acts on the numerator only. In the infinite-time free test use a **unit Fourier coefficient** for transfer −2P, so ∂ is twice the derivative with respect to the real cosine amplitude when the two Fourier components are distinct. The small finite-period test below uses the real cosine directly.

### Deriving the response

For scalar spatial momenta a→b=a−2P and unchanged Euclidean frequency put s=4 sin²(p₀/2) and

    A=Πᵢ [1−q+q cos((aᵢ−bᵢ)/2)]
    C=Πᵢ [1−q+q cos(aᵢ/2)cos(bᵢ/2)],   q=2/3.

The first product comes from averaging the diagonal corner density. The second comes from the two transported means. Differentiating the spatial and temporal weights gives the insertion

    V(s)=m²+6h(A−C)−h C s+2ξ Σᵢ 4 sin²((aᵢ−bᵢ)/2).

Thus ∂G_{b,a}=−V(s)/[h²B(a)B(b)(s+z(a))(s+z(b))]. For g(z,t)=exp(−Et)/(2 sinh E), invert in time by taking the divided difference of V(−z)g(z,t) between z(a) and z(b), then dividing by h²B(a)B(b). At equal arguments use its derivative. Both flavor insertions contribute equally. The numerator is 2Σ_a ∂G_{a−2P,a}(t) G_{P−a}(t), the denominator Σ_a G_a(t)G_{P−a}(t). A direct 256-period frequency sum at L=8 matches the infinite-time formula at lags 2 and 8 within 10⁻⁹.

A useful cancellation occurs for a=P, b=−P. On shell the minimal insertion on an axis is exactly 2m². On a two-axis ray it is 2m²+h x₁x₂/3. This follows by expanding 1+A−2B. The curvature term adds 2ξ times the spatial Laplacian eigenvalue at 2P. A weak minimal response can therefore be changed substantially with no change to the uniform clock.

### The unchanged spectator selects the asymptotic slope

Only double poles contribute a term linear in lag after dividing by the ground exponential. A first-order one-body insertion leaves the other momentum P−a unchanged. Its initial and final two-body occupations must therefore both minimize the relevant energy. Enumerating the momentum torus gives a sharp contrast at identical coordinate P=2π ray/8.

* At L=8 the minimizers are (0,P) and (P,0). One placement of a given active flavor leaves a zero spectator in both the P and −P ground spaces. The degenerate contribution to R(t) survives.
* At L=16 and 32 the respective unique minima are (P/2,P/2) and (−P/2,−P/2). There is no common spectator. Individual ground exponentials can contribute a constant via virtual excitations, but the slope vanishes. This is a free two-particle selection rule. A bound state, interactions or a many-body insertion may change it.

The reported slope is R(t)−R(t+1). The asymptotic coefficient is computed separately from the simultaneous minima, weighted by the two free pole residues and the on-shell insertion. [wave.log](wave.log) includes both directions, both ξ and all sizes.

| Ray | L | ξ | t=2 | t=8 | t=32 | Asymptote |
|---|---:|---:|---:|---:|---:|---:|
| 100 | 8 | 0 | −.14065 | .04790 | .04914 | .04914 |
| 100 | 8 | 1/6 | 1.73999 | 1.68705 | 1.68715 | 1.68715 |
| 100 | 16 | 0 | −.18171 | −.03565 | −.00500 | 0 |
| 100 | 32 | 1/6 | 1.39318 | .24057 | −.07410 | 0 |
| 110 | 8 | 0 | −.08894 | .08058 | .08615 | .08614 |
| 110 | 8 | 1/6 | 2.29095 | 2.50353 | 2.45002 | 2.44951 |
| 110 | 16 | 1/6 | 1.55193 | .48126 | −.20390 | 0 |
| 110 | 32 | 1/6 | 1.48068 | .12940 | −.07540 | 0 |

The first numerical comparison at t=300 missed a 10⁻⁷ convergence check for L=32. For example the 110 rival still gives −.00049832. The replay retains those rows, factors out the ground exponential to avoid underflow and includes a later analytic-sum check at t=4096. The latter agrees within 10⁻⁷. This is a summation over ideal infinite-time modes. A T=16 correlator cannot observe such late lags. The switch between the two volumes demonstrates why a vanishing mixing slope alone cannot diagnose gravitational decoupling or establish binding.

## One fluctuating link at finite coupling

[conditional.py](conditional.py) takes a periodic 4×2×2×8 coarse box. Fix all half-grid links to unity except one temporal link leaving an integer corner. Integrate its compact angle θ and the complete two-flavor Gaussian measure. Include the discrete average over coarse translations of the link. This is a deliberately restricted Wilson ensemble. The small box and the fixed links prevent an interacting phase or speed inference. The distinct-flavor correlator and its response do include scalar feedback.

For an incident face of dimension k that link appears only on routes ending at the origin corner with time last, a fraction 1/k of its routes. Write the transported mean as M+uB with u=exp(−iθ)−1, where B includes this fraction and the corner factor 1/2^k. Then |u|²=−u−conj(u). This allows exact assembly of H(θ) and its lapse derivative from three matrices. At flat lapse the quadrature weight is proportional to

    exp[−6β(1−cos θ)] det(H(θ))⁻² dθ/(2π).

Use P=(π/2,0,0), time lag 2 and lapse cos(πx). Translating the fluctuating link by one coarse x step reverses both the lapse profile and the cross correlator. Thus the unperturbed cross average vanishes. The two cosine components coincide at integer sites but can differ on faces. The implementation keeps the actual face centers throughout. The temporal and transverse translations are covered by summing all source positions.

For the derivative at the origin, with H′ including ξ, R has three terms.

* The propagator variation −G H′ G on both contractions.
* The scalar weight derivative −2 Re tr(G H′) multiplying the cross correlator.
* The Wilson weight derivative β(1−cos θ)(4+√2) multiplying the same correlator. Four plaquette centers have x=0 and two have x=±1/4.

The last two terms need no further mean subtraction since the translated cross average vanishes. The following values use the real cosine convention and include all three terms.

| β | ξ | Flat diagonal | Propagator | Scalar weight | Gauge weight | Total |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 0 | .08248731 | −.585291 | −.00000947 | −.000570 | −.585870 |
| 2 | 1/6 | .08248731 | −8.561283 | −.00005838 | −.000570 | −8.561911 |
| 4 | 0 | .08287228 | −.585309 | −.00000261 | −.000307 | −.585618 |
| 4 | 1/6 | .08287228 | −8.561405 | −.00001612 | −.000307 | −8.561728 |

At fixed unit links the two real-space derivatives are −.585334703 and −8.561577609. Independent finite-period Fourier sums agree within 10⁻⁹. For each β, 96 versus 144 Gauss–Legendre nodes agree within 10⁻⁷. Explicitly changing the lapse by 10⁻⁵, summing both translated parities and recomputing the determinants and correlators verifies the derivative within 10⁻⁵. These deterministic checks quantify arithmetic consistency, without a statistical extrapolation to the full gauge integral.

## Vacuum and identifiability

At fixed geometry a shift cΣ_x N_x multiplies the partition function by a configuration-independent factor. At N=1, f=−ln Z/V increases by c. The normalized pair records are unchanged. The test verifies c=.125. For the alternating profile Σ cos(πx)=0, this shift has no linear modulation. Under a uniform lapse it changes the absolute derivative per site by c. With dynamical volume it changes a cosmological source, subject to the gravitational prescription.

There is a large convention dependence even before choosing c. Keeping the same action but replacing w_f d²χ/π with d²χ/π shifts f by 2Σ_S ln w_S per coarse site. At unit lapse the value is −75.30810184. The derivative is exactly 2(7×5−8)=54. These factors cancel from normalized records at each prescribed geometry. They cannot be extracted from the flat photon or pair clock. No G or vacuum-energy normalization is fixed.

The LAW-0175 distinction between fixed spatial volume and fixed diamond count remains. Changing a lapse does not derive a spatial-volume constraint from counts. LAW-0188's neutral spectral projection generated a spacelike commutator, its absolute entropy coefficient depended on the cutoff, and the finite radial shape test missed the area prediction. This Euclidean face calculation does not repair those rank, locality or entropy failures. No map from the positive face transfer to the Lorentzian sprinklings is asserted.

**Time.** A chosen periodic transfer direction, a lapse prescription and a fixed step define the energy readout. The pair rest energy can calibrate that readout, but does not select its own dynamics or remove relative redshift differences.

**Distance.** Positions of sites and centers, the half-grid ruler and total momenta come from the supplied incidence and periodic spacing. A spatial modulation tests the response to that imposed profile. Reconstructing a length standard independent of these inputs remains open. A fundamental metric that reproduces the same records is still allowed.

## Replay and scope

Run `bash geometry/replay.sh` from LAW-0189 with Lean 4.19 and the parent Python dependencies. The script checks the local design hash and compares all logs. [Lean](Lapse.lean) verifies eight cleared integer identities, including reversal, divided differences, pair calibration and measure normalization. [Z3](checks.py) verifies algebraic implications and finite spectator constraints. These certificates do not prove the interpretation of a numerical spectrum. No previous failed gate is reset. Manuscript on hold.
