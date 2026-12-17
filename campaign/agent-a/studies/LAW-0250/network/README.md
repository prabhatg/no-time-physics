# How much entropy can a moving network of screening charges produce?

**Conditional exclusion on a specified trajectory.** The one-current limit of [LAW-0249](../../LAW-0249/transport.md) depended on the number of reversals of a macroscopic charge. Here no charge reversal count, stationary spectrum, rate limit or chemical cap is required. The price is control of the moving equilibrium and the change in susceptibility. Rate gating matters. A constructive rival with two charges dissipates over 30 times the single-coordinate ceiling in 16 cycles.

[Design](protocol.md) · [Input](passage.csv) · [Kernel checks](Budget.lean) · [Axioms](Budget.log) · [Arb and Z3](check.py) · [Results](check.log)

## Path bound

Measure comoving charges X and reaction entropy H in units of final comoving entropy S_f. Take H initially zero. For the positive susceptibility matrix χ on an independent set of charges define C=a³Tχ/S_f, so μ/T=C⁻¹X in the quadratic free energy approximation. Suppose reaction columns S carry the dimensionless biases Sᵀh, with h a charge potential. Local detailed balance of the deterministic transport then gives

    X′=S j,     H′=(h−C⁻¹X)ᵀX′ ≥ 0.

For example j=D Sᵀ(h−C⁻¹X) with any positive semidefinite mobility D in comoving units suffices. No external sources of X are allowed. This bounds dissipative reaction entropy, excluding heat from other sectors and equilibrium charge fluctuations. Rates may vary by arbitrarily large factors. Set Y=Ch, r=X−Y, w=C⁻¹r and

    W²=rᵀC⁻¹r+2H,     l=√(Y′ᵀC⁻¹Y′),     C′ ≥ −2γ C,    γ≥0.

Differentiating cancels the reaction currents exactly. The two remaining terms satisfy

    2 W W′ = −2 wᵀY′ − wᵀC′w ≤ 2 W l + 2 γ W².
    √(2 H_f) ≤ W_f ≤ exp(∫γ) [ W_initial + ∫l ].

Use Cauchy–Schwarz in the C metric and an integrating factor. At zeros apply the same comparison to √(W²+ε²) and take ε to zero. Assume absolutely continuous histories and uniform positivity on a compact interval. Simultaneously varying eigenvectors and eigenvalues are permitted. For abrupt changes of setting at fixed X,H with C_new⁻¹ ≤ R² C_old⁻¹ and R≥1, the triangle inequality gives W_new ≤ R W_old + ‖ΔY‖ in the new inverse metric. Ordered steps suffice for this discrete statement. No elapsed duration or rate calibration enters it. A constant setting with X initially in equilibrium yields zero.

The extra metric cost is real. Cycle a scalar capacity from 1 to 2 and back with h constant, starting at X=h. Let X equilibrate after each change. Entropy per cycle is h²/4+h²/2 although net charge and work h ΔX return to zero. Changing the medium supplies free energy. A drive-variation bound alone is impossible. Even at zero bias a pre-existing deviation can be amplified by contracting C.

## Electroweak consistency test

I reused the earlier [spectator calibration](../../LAW-0249/anomaly/README.md) and [sample history](../../LAW-0249/passage.csv) with a separate bound and evaluator. In B,L coordinates χ/T²=K has entries (20/33,2/11,21/22) in BB,BL,LL order. With winding column (3,3) and h=c d, d=φ̇/(fT), the constraint is 3(c_B+c_L)=1. The minimizing c_B=17/79 gives cᵀKc=4/79. Additional reactions violating L alone require c_B=1/3,c_L=0, costing 20/297. Opposite biases on equal columns cannot be written as a common charge potential. Such a cycle can dissipate at X=0. This is the escape of the preceding study. A new carrier population would require a new susceptibility and reaction matrix.

Use 76 samples from mt=418 to 568 on the previous all-temperature, two-current extrapolation. It failed ignition. This counterfactual asks whether a screened replacement could generate its hot entropy while retaining the same calibrated drive and history. Start X=0. Interpolate d and A=ln[(aT)³/S_f] linearly between samples with S_f taken at 568. Then C=exp(A) K. On each segment with k=cᵀKc,

    ∫l ≤ √k exp(max A/2) [ |Δd| + max|d| |ΔA| ],     ∫γ = max(0,−ΔA)/2.

The data give nondecreasing A, so doubling the negative variation cost alone changes nothing. For a scalar multiplier exp(z) of K with z initially zero and total variation ≤.01, increase the length bound by .01 max[√k exp(A/2)] max|d| and multiply initial plus length by exp(.005). Allow another .005 in ∫γ. This is a correlated stress, with no measured covariance implied.

| Screen | Full grid entropy cap | With scalar stress | Largest stressed cap over three grids |
|---|---:|---:|---:|
| B and L | 9.729×10⁻¹⁰ | 1.011×10⁻⁹ | 1.369×10⁻⁹ |
| L violation allowed | 1.294×10⁻⁹ | 1.344×10⁻⁹ | 1.820×10⁻⁹ |

The target (S_f−S_i)/S_f exceeds .9999999999. Arb bounds the exact decimal interpolants at 128 and 192 bits. The tabulation does not certify the true between-sample variation or the underlying gravity integration. Large initial charge, a changing particle spectrum, a different trajectory or an additional heat source could change the conclusion. This calculation only tests the assigned equilibrium plasma.

## Counterexample to extending the single-charge cycle law

Set C=κ I, κ=4/(79×40), h=e₁ d and drive d=A sin θ for n full cycles, starting from zero charge. Here A=.001 denotes the amplitude. For one passive coordinate the chemical potential remains in [−A,A]. Integrating by parts gives H ≤ 4n κ A² because the endpoint storage is nonnegative, the endpoint drives vanish and the total variation is 4n A. A common nonnegative scalar modulation of one fixed positive semidefinite symmetric rate matrix obeys this same ceiling by diagonalization and summation of squared drive projections. For arbitrary passive matrices the path bound gives H ≤ (4n)² κ A²/2.

The larger scaling is approachable. Resolve two orthogonal coordinates. Keep rates zero between drive extrema. In units of A let the screening error be e=(X/κ−h)/A. A reaction with unit column u, bias uᵀh and large integrated relaxation projects e onto the line perpendicular to u. Its entropy in units κ A² equals half the squared norm lost. At each extremum choose L=1024 successive lines making angles jπ/L from the first axis for j=1,…,L. The resulting projection product reverses the axial error with gain g=cos(π/L)^L. Reuse the same bank every half-cycle. Start at the first extremum with error magnitude 1. Each next extremum adds 2 to the reversed magnitude. The last return to zero drive adds 1. Finally discharge both coordinates at zero drive. Every rate is passive and the drive assignment is fixed. The external gating changes which charge combination can relax.

For n=16, g≈.99519244, the normalized entropy is 1946.62 versus the one-coordinate limit 64 and universal limit 2048. The absolute fraction is 2.4641×10⁻⁶. The dimensionless chemical norm stays below or equal to .065 since the error norm is bounded by 64 and the drive by 1 in amplitude units. As L grows the gain approaches unity, saturating the path bound for each fixed n. Holding a chemical cap at arbitrarily large n requires reducing the amplitude. No unbounded heat at fixed small chemical potentials was established.

A finite relaxation depth 12 per projection leaves a suppressed normal component. The difference from the ideal sequence accumulates by at most 32π×64 exp(−12), since each ideal projection removes at most 64 sin(π/L) of normal error and each actual update is nonexpanding. Final discharge alone with depth 12 then yields over 1756 normalized units. These gates assume the field can be held at the extrema or the pulses squeezed arbitrarily near them. For a strict sine with a fixed finite sequence, continuity in pulse location and width permits approximation at sufficiently high rates. Independent scheduling, directional control, a reservoir holding capacity fixed and the work of the controller are external resources. No 1024-channel Standard Model realization is inferred. A controlled sign-reversal experiment could test the 64 versus 1756 gap by measuring reaction heat with the controller cost independently removed. No calibrated detector for this plasma is known.

## Verification and scope

Run `bash replay.sh` or `bash replay.sh --skip-lean` in the parent environment. Eight Lean results check the midpoint free energy identity, derivative comparison, discrete metric step and induction, projector accounting, pulse, rotation and pump algebra. Five Z3 exclusions and three witnesses check the charge assignments, metric inequality, scalar bound and work loopholes. The matrix differentiation, integration, projection geometry, interpolation assumptions and thermodynamic interpretation are analytical. The ideal cycle examples are synthetic. The earlier cosmological trajectory is numerical. No likelihood was fitted. Charge and setting order can bound entropy from records if capacities are calibrated. The cosmological application uses metric time, physical volumes and an imported temperature scale. A fundamental metric with identical records remains possible.
