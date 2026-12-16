# Can a correct moving mass conceal a different stress?

**Certified for a finite effective action.** Varying a coupled pair of fields before eliminating the upper channel gives the same minimal stress as varying the scalar inverse afterward. Omitting their binding gives an incorrect total energy and a nonzero integrated pressure at rest. But a curvature coupling can preserve both poles and *all elastic one-insertion matrix elements* and still change the response of the ground state to a static metric wave at second order.

[Forecast](plan.md) · [Two-vector strip](band.py) · [Algebra](algebra.py) · [Lean](Stress.lean) · [Metric insertion](check.py) · [Scores](check.log) · [Exploratory second-order test](extension.md) · [Wave results](ripple.log)

## Interacting input

**Analytical assumption, certified finite coefficients.** Use the [LAW-0206 charge-even strip](../../LAW-0206/boost/README.md) through fourth order, with its [unchanged band code](band.py). Opposite charges ±λe of unit mass couple to the two vector modes at masses 1/2,1 with squared weights 1,1/16. Use the tower charge e²=16π²/z₀=.499698104… . The projection retains the two-vector sectors, both emission orders, normalization, recoil and negative-band Compton matching. It supplies moving one-body pole subtractions. In the even endpoint and center basis let d,u,v be the rest Hamiltonian coefficients at orders zero, two and four, and g=λ². The rest operator and its attractive contact are

    A=d² + g{d,u} + g²(u²+{d,v})
    C=A−ffᵀ/c,     f=(√2,1)ᵀ,      c=fᵀ(A−m²I)⁻¹f.

Only calibrate when m² lies below the lowest eigenvalue of A. The supplied two-component scalar action on a background metric with signature (+−−−) is

    S=½∫√−g_metric [(∂μΦ)ᵀ∂^μΦ−Φᵀ C Φ].

Holding C constant in this covariant basis is a prescription for metric completion. It retains a calculated interaction but discards its spatially resolved constituent structure. This test does not vary the regulator, angular basis, vertices, loops or decay cuts of a full gauged fermion theory. Both duration and length scales are supplied, and a fundamental metric is allowed.

**Certified.** For h=1,g=1, the 1.50 calibration succeeds and 1.99² exceeds the lowest eigenvalue 3.071677. For h=.5,g=1 the lowest value is −2.129706. Both g=.01 panels admit both masses. All five allowed cases enter every test. The higher pole is a discrete excitation of this truncation. It need not survive as a stable particle above the physical continuum threshold.

## Two routes to the same moving insertion

**Analytical reduction with exact algebra and interval tests.** Write s=p², t=p′², q=p′−p, Q=−q². The Hilbert vertex in this basis is

    Γ^μν = (p′^μ p^ν + p′^ν p^μ − η^μν p′·p) I + η^μν C.
    q_μ Γ^μν = p^ν(tI−C) − p′^ν(sI−C).

Put C=[[d₀,b],[b,a]]. Eliminating the endpoint channel at stationarity gives K(s)=s−a−b²/(s−d₀) and lifted column w(s)=(b/(s−d₀),1)ᵀ. Then

    D=w(t)ᵀw(s)=[K(t)−K(s)]/(t−s),
    H=w(t)ᵀ C w(s)=sD−K(s)=tD−K(t).

Thus the scalar insertion uses D for the kinetic tensor and H for the metric term. The formula includes the variation of the mixing and heavy mass terms. At equal arguments D=K′. Normalize both on-shell external states by 1/√K′ on the corresponding leg. At the two distinct poles D=H=0. [Z3 and exact polynomials](algebra.log) check the identities off the eliminated singularity. This derivation is algebraic and can continue to nonsingular complex arguments with analytic external columns. The numerical domain here is real and stable only.

In the lab the strip rotates the internal basis by R_p=exp(g X_p) as determined by Born matching. [The verifier](check.py) obtains X from the direct density and transverse products and checks those against photon elimination at P=0,5,6,8. Specifically, with z=|p⃗|²/4, x=√(1+h²+z), y=√(1+z), H₀=√(1+h²), the endpoint-center element of the second-order Hamiltonian is

    V(p)=−√2 e²√(xy/H₀) [ρ v₀/h²−T] [1/(v₀+1/4)+1/(16(v₀+1))],
    v₀=h²−(x−y)²,    ρ=[1+(1+z)/(xy)]/2,   T=[1+(z−1)/(xy)]/2.
    X_p = J [V(p)−(H₀+1)V(0)/(x+y)]/[2(y−x)],    J=[[0,1],[−1,0]].

Carry both external legs. With C_p=R_p C R_pᵀ and W=R_p′ R_pᵀ the insertion R_p′ Γ R_pᵀ contracts to

    p^ν(tI−C_p′)W − p′^ν W(sI−C_p).

This is a basis change at fixed flat external momenta. It does not derive a generally covariant nonlocal change of variables. The check tests all sixteen components at forward and Q=.25,1,4, including unequal off-shell s=0,t=−1 at Q=1, both poles, and the transition. In the wave rest frame take q=(0,√Q,0,0), p_x=(s−t−Q)/(2√Q), then boost the elastic pair to center momentum P along x or z. For the transition use a z boost. The upper elastic pole is checked with the z boost. Omitting both vertex rotations while rotating the external states changes the lower elastic 00 reading by at most .06313% in the 120 nonzero-transfer tests. The 1% gate alone would not resolve the basis error.

## Energy and stress support

**Certified.** For a normalized ground column u write F=uᵀd²u, V=uᵀ(A−d²)u, L=uᵀ(C−A)u. At h=1,g=1,m=1.50 the values are 4.806765, −1.696277 and −.860489. They sum to m²=2.25. The full forward insertion divided by 2E gives energy E and stress pᵢpⱼ/E. Dropping the interaction terms in the metric insertion while keeping the same state adds (F−m²)/(2E) to the energy and subtracts that amount from each diagonal spatial stress. At rest this gives .852255 excess energy and −.852255 spurious pressure integrated over space per axis. Dropping only the rank-one term gives .286830 excess energy. At P=5 the excesses become .244894 and .082420. The interaction term supports the stress balance. These are metric matrix elements in the same state, not a second calculation of the pole after deleting its binding.

## Rival invisible in the elastic response

**Certified counterexample.** Add a scalar-curvature interaction with coefficient normalized so that its first vertex is

    δΓ^μν=(q^μq^ν−η^μν q²)B,     B=[J,C]/10

in constituent units. B is real symmetric, the contraction vanishes, and the flat action is unchanged. Between any two eigenstates the commutator is their signed eigenvalue difference times the corresponding J matrix element. [Lean](lean.log) checks this cleared cancellation and the nonzero transition implication. No elastic first insertion detects the rival, at either mass. But for Δ=M_exc²−m² the absolute yy transition is QΔ/10, since a real orthonormal pair gives |J₁₂|=1. It is .599354 at Q=1 in the unit-spacing, full-coupling deep case. The minimal transition vanishes. Eliminating a channel and keeping only the minimal divided difference loses this allowed transverse operator.

**Exploratory, certified second-order discriminator.** Prescribe a static metric ripple whose linear coupling to the yy insertion is ε cos(kx), Q=k², with initial spatial momentum along z. Compare the two actions through order ε². The direct second variation of the added curvature term has internal matrix B and vanishes on the ground branch. The minimal vertex cannot connect the branches, so its mixed contribution vanishes as well. Each of the two Fourier modes contributes an off-diagonal matrix element of magnitude QΔ/20 per ε. The virtual upper channel has squared-energy denominator −(Q+Δ). Consequently the difference in the coefficients of ε² is

    δm² = −Q²Δ²/[200(Q+Δ)],     δE=δm²/(2√(m²+P²)).

[An independent matrix evaluation](ripple.py) keeps both channels in the intermediate inverse and rotates each intermediate momentum separately. All 60 comparisons agree. For h=1,g=1,m=1.50 the predicted coefficient δm² is −.02568263 at Q=1 and −.28756572 at Q=4. Allowing a single curvature-squared contact proportional to Q² can hide Q=1 but then leaves +.12335635 at Q=4. Z3 excludes cancellation at any two distinct positive Q by that single coefficient. Independent higher derivatives, a continuum of excited states or a different curved completion can change this result. This is a response to a prescribed static background. No free gravitational radiation measurement or empirical claim is implied.

Run `bash replay.sh` with the parent toolchain. Both physical logs use 320-bit Arb/Acb and absolute display error below 10⁻¹⁰. Matrix equalities require enclosures containing zero with magnitude below 10⁻⁵⁰. The integral variation and model interpretation lie outside the formal checks.
