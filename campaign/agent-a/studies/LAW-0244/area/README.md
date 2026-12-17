# Does entropy-normalized area exclude focusing?

**Only for a resolved two-dimensional ensemble with an explicit measure.** I received the suggested area identity and its proposed implication before reading the [prior thermal calculation](../../LAW-0243/thermal/README.md). The identity follows directly from the homogeneous action. Its interpretation as a probability bound needs initial-state information.

[Protocol](plan.md) · [Lean algebra](Section.lean) · [Z3 controls](checks.py) · [Replay](replay.sh)

## Independent derivation

For flat homogeneous metric gravity take M² f(R)/2, Φ=f_R and a locally invertible, regular branch. Write W=(RΦ−f)/(6m²), so W_Φ=R/(6m²). The positive constant m sets units. The quadratic model gives W=(Φ−1)²/4. Use Jordan proper time t. Integrating the curvature term by parts in a unit comoving volume gives the gravitational Lagrangian

    L_g = −3M² a³(ΦH² + H dΦ/dt + m² W).

The momentum of Φ is −3M² a³ H. On a section of fixed scale factor a the gravitational two-form is proportional to a³ dΦ∧dh with h=H/m. To check that no additional matter direction changes this conclusion, impose a common conserved-fluid history r(N)=ρ/(3M²m²), independent of Φ and h at each N=ln a. The lapse constraint and the definition of curvature give

    Φ_N = (r+W)/h² − Φ,          h_N = W_Φ/h − 2h.

Set P=exp(3N) h. The N Hamiltonian K=−exp(6N)(r+W)/P−ΦP gives Φ_N=K_P, P_N=−K_Φ. Equivalently the divergence in (Φ,h) is −3. This derives the result without differentiating the tabulated trace. Neither the numerical crossover shape nor a strictly quadratic potential is required.

On regular trajectories with h>0 and one common monotone thermal clock, e^{3N}s constant implies conservation of dΦ dh/s between fixed-temperature sections. Here s is physical entropy per physical volume. The section variable presumes an expansion law and temperature calibration. It establishes no order-only clock or length and allows a same-record metric.

## Weight of the abundance annulus

Return to the quadratic model and the parent's approximate energy projection. At a fixed endpoint write y=Y−F−p₀, v=V−V₀, Φ=1+Y, B=r+Y²/4 and L=√(V²+4ΦB). Assume the offsets F,p₀,V₀ and s are independent of state on this section. On the expanding branch 2Φh+V=L, so |∂h/∂V|=h/L. Define

    q = y Φ^(−1/4)/√s,        w = v Φ^(−3/4)/√s.

The cold projection is proportional to q²+w². For Φ>0, B>0 and y/(4Φ)<1, its exact area conversion is

    dY dh/s = [1−V/L] dq dw / [2(1−y/(4Φ))].

Thus any complete annulus R₁²≤q²+w²≤R₂² with |y/(4Φ)|≤d<1 has weighted area between

    π(R₂²−R₁²)(1±ε) / [2(1∓d)],       ε=min(1, |V₀| / min √(4ΦB)),

where the lower bound takes the minus sign in the numerator. At fixed y the two signs of w are paired. The odd function V/L cancels at V₀=0, and its slope is at most 1/√(4ΦB). The bound follows by translating the pair by V₀. This cancellation requires a complete symmetric target. For an incomplete accessible part use the full annulus as an upper bound on its measure. The Jacobian is exact for these coordinates. The conversion from their radius to today's cold density still inherits the dynamical approximations of LAW-0243.

If an initial probability density is bounded by K₀ relative to dΦ dh/s, the unconditional chance of entering the target is at most K₀ times its weighted area, capped at one. All prepared trajectories are in the denominator. Conditioning on survivors would require their probability. An initially uniform wide disk gives an area ratio. A singular or highly concentrated prior may invalidate the inference entirely. For example, specified-phase data occupy zero area. A determinant-one map diag(.01,100) narrows the first coordinate a hundredfold. This algebraic check concerns projected widths only and does not assert that this specific map follows from the gravity action.

## Physical rival

Suppose a homogeneous extra radiation component converts into visible equilibrium radiation on a common scale-factor section. Take pre-transfer visible density 1 and reservoir density 15 in arbitrary units, with initially negligible visible-sector entropy contribution from the reservoir by definition. In the fast limit a, Φ, h and total density are continuous. For a fixed visible species count, T doubles and visible s increases eightfold. The transfer is compatible with a zero total trace in both ideal radiation phases. It changes the visible temperature history and requires an additional component and interaction. Matching the total homogeneous expansion alone cannot exclude it. The reservoir's own entropy and any entropy production must be included in a complete microphysical model.

More generally for common scale-factor endpoints define D=(a_f³s_f)/(a_i³s_i). For the same state-independent total r(N) the transported area in dΦ dh/s contracts by 1/D. For a state-dependent transfer, r or the endpoint N can itself depend on the trajectory, so this simple correction can fail. The ideal electroweak result stands within its specified matter model. Distinguishing this rival needs an independent visible entropy or temperature-to-expansion calibration across the release.

The six Lean results check the trace cancellation, transport algebra, Jacobian factors, paired cancellation and inverse bound. Z3 checks the transport, transfer example, mismatched energy control and projected-width example. The variational derivation, integration, slope estimate and physical interpretation are analytical. Run `bash replay.sh` in the parent environment or supply `--skip-lean` for the solver replay alone.
