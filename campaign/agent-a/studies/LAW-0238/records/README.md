# Equal expansion can hide two clocks. An active tensor record can separate them.

[Protocol](plan.md) · [Additional holdout](extra.md) · [Conditioning](finite.md) · [Calculation](shear.py) · [Log](shear.log) · [Parent degeneracy](../../LAW-0237/records/README.md)

**The third visible reading rules out a nearby local massive tensor that fits the first two readings**, in a calibrated, linear, retarded experiment. The hypotheses use precisely the same background expansion. An unknown difference between the hidden initial conditions can defeat an impulse test. A freely chosen response kernel remains an exact rival.

## Derivation in the visible frame

Use the equal-radiation branch A=1/2, B=0 with r=1−2p and p=.0086543123993. Choose an external frequency μ as the unit. Here H=H_L(0)/μ, k is the comoving angular wave number in units μ with light speed one, m is the odd pole mass in the same units, x is dimensionless visible conformal time, and R(0)=1. The visible Friedmann equation 3H_L²=2ρ_L/M² is independent of m. Thus R=1+Hx. Put c=p/r, e=H²/(cm²), Q=e/R⁴. The time and spatial hub-to-leaf ratios are

    b²=1−Q,   a=(1+Q)/b,   W=(a+b)/2=1/b.

For H=.03 the choices m=1,1.3 give initial (a,b)=(1.163234,.947526) and (1.094065,.969294). Take a transverse traceless spatial Fourier mode at k=.5. Use visible and hidden leaf shears h_L,h_R and hub shear z, with spatial strains entering as exp(2h). Matter is perfect radiation with zero background anisotropic stress. A weak transverse traceless stress is applied to L. Such stress has vanishing spatial divergence and trace, consistent with linear conservation. The pump, energy cost at the next order and ability to set up this extended mode are external assumptions.

The [leaf restoring coefficient](../../LAW-0237/condensate/README.md) is m²bW=m² and acts on h_i−z because a common shear leaves the link unchanged. In visible conformal coordinates the Einstein kinetic coefficients, dropping a common factor, are pR² for each leaf and rR²b³/a on the hub. The link potential is pR⁴m²(h_i−z)²/2 per leaf in the normalization with half the kinetic coefficient multiplying each velocity square. Its reciprocal variation drives the hub. With u_i=R h_i and prime denoting d/dx,

    u_i″+(k²+m²R²)u_i=m²R³ z + F_i,
    z″+B_h z′+[(ak/b)²+2λR²]z=λR(u_L+u_R),
    B_h=(log(R²b³/a))′,    λ=cm² a/b³.

Only F_L is nonzero. The hub coefficient also follows from the dual stress using W_dual=(1/a+1/b)/2. In the flat limit the poles have squared masses 0,m²,m²/r. The odd mode is invisible to the hub but still present on L. The source on L excites both symmetric and antisymmetric combinations.

## Short-time record and an adversary

For an ideal impulse normalized to u_L′(0+)=1 with other changes zero, write Ω=k²+m². Direct differentiation gives the visible derivatives of orders zero through five,

    0, 1, 0, −Ω, −4Hm², Ω²−6H²m² + m²λ(0).

SymPy checks the identities. The third derivative determines the mass if k is known. With an independent H>0, the fourth derivative also separates the mass and k. The fifth term detects a response mediated by the hub. The combination λ(0)/(cm²)=(1+e)/(1−e)² increases strictly on [0,1). In this family the inferred time ratio can thus be checked against the visible background prediction. These derivative tests assume the calibrated linear action. A delta function probes arbitrarily high frequencies, so use the finite test below for comparisons.

A hidden initial change z′ alters the third derivative by m²z′ when initial shears vanish. More generally, the map from the six initial values in position-velocity pairs on L, hub, R to visible derivatives of orders 0–5 is triangular with diagonal 1,1,m²,m²,m²λ,m²λ. Time derivatives of the coefficients affect earlier state components only. The determinant m⁸λ² is nonzero. Any six observed jet values can therefore be matched at any trial positive mass on this regular branch if the initial states are free. The code checks the frozen determinant. Four Z3 exclusions and two satisfiable controls cover moment identification, spatial uncertainty and a hidden kick. Active differencing must cancel free incoming modes, through matched preparations or a calibrated causal response estimate. Uncontrolled correlations with the drive evade this argument.

## Three finite readings at the same calibrated wave number

Set the forcing in the canonical leaf equation to 30x²(d−x)²/d⁵ on [0,d], d=.25, then zero. Use the difference from an undriven preparation, initially zero, and an infinitesimal overall amplitude. A constant gain absorbs the amplitude and the detector normalization. Match u_L(.5), then read ratios u_L(1)/u_L(.5) and u_L(1.5)/u_L(.5). Both numerator and denominator use the observed R times the same visible strain. The shape has continuous first derivative and finite duration. Its spectral tails still require checking against an actual source and cutoff.

| Model | Ratio at 1 | Ratio at 1.5 |
|---|---:|---:|
| Massless Einstein tensor | 2.27290109 | — |
| Full, m=1 | 2.02931779 | 2.41163413 |
| Full, m=1.3 | 1.86789860 | — |
| Fixed hub, m=1 | 2.02917838 | — |
| Fixed hub, m=1.3 | 1.86754806 | — |
| Local massive tensor refit to first two full m=1 readings | 2.02931779 | 2.4108937 |

The full masses separate for symmetric fractional errors below 4.1419% per ratio. At fixed mass the more difficult hidden response comparison requires errors below 3.435×10⁻⁵ for m=1 or 9.384×10⁻⁵ for m=1.3. The independent error bands are a deterministic budget on the final ratios. A common gain cancels, a time-dependent gain does not.

**A stronger local rival.** Keep the visible expansion and forcing, remove z and let a local tensor mass refit. By continuity at least one match to the first ratio lies between .999707183029 and .999707183031. The third ratio differs by about .0007404. Even letting both ratios deviate by ±10⁻⁵ fractionally in each model, no local mass between .99 and 1.01 at fixed k matches both. The certified remaining separation exceeds .00044 in the second ratio. This bound does not cover free k, varying gains, a frequency-dependent mass or remote branches of the fit. The nearby mass can alternatively match the third impulse derivative by shifting k² from .25 to .250586, at the cost of spoiling the fourth derivative. Integrating out the hub and R yields an exactly equivalent visible equation with a retarded memory kernel and state-dependent forcing. These records cannot establish that hidden metrics are fundamental.

## Verification

[Arb](shear.log) encloses the linear response with 180-bit arithmetic. Clear the hub equation by D=R(R⁴−e)²(R⁴+e), positive and increasing. On each quarter interval use a degree-28 polynomial constructed by canceling residual coefficients in ascending order. Sum the absolute residual coefficients weighted by (.25)^j, dividing the hub residual by D at the left endpoint. This gives a defect bound δ. The first-order matrix row-sum norm is bounded by 5. Carry forward the error by exp(5d)(previous error+dδ). Endpoint arithmetic is enclosed separately. DOP853 in the original equations agrees on each first ratio to 10⁻¹¹. The first polynomial setup attempted unsupported division by a scalar ball. Multiplication by the reciprocal resolved it before scoring.

For the exact nearby match, the local first-order matrix and its mass derivative have norm ≤3. The unit-integral pulse bounds the state by exp(3x) and its mass sensitivity by 3x exp(3x). This encloses the holdout across the fit bracket. For noisy calibration let U=.25+m²R². Throughout [.99,1.01], U<1.4 and both mass derivatives are bounded in magnitude by 2.3. The retarded Green function for u″+Uu has upper bound t=x−s and lower bound t(1−1.4t²/6) through x=1.5. Before its first zero the solution from unit velocity is concave, so integrating the equation twice gives the lower bound, still positive. Thus |u|≤x and u(.5)≥.375(1−1.4×.5²/6). Differentiating with respect to mass and convolving twice bounds the first derivative by 2.3x³/6 and the second by that plus 2(2.3)²x⁵/120. The quotient rule then bounds both ratio curvatures. A central secant over 1±10⁻⁵ plus these curvature bounds encloses both slopes across the full interval. The first slope stays strictly negative. Applying the mean value theorem twice transfers calibration uncertainty to the holdout.

Run **bash replay.sh** with the parent dependencies. The idealized calculation tests linear tensor response only. No constraints on nonlinear source completion, surviving scalar instabilities or measured sensitivity are inferred.

## Separate time and distance costs

The gates use x=μ∫dτ_L/R, requiring a calibrated proper clock, a measured expansion and a clock reference for the source. For this background μΔτ_L=x+Hx²/2. The scale factor ratio and the wave number require independent spatial calibration, for example a comoving array tied initially to local rods. A local strain reading could use a polarization-aligned freely falling short baseline at an antinode compared with the undriven case. The extended Fourier preparation requires phase coordination before launch, a known orientation, clean detector response and isolation of the intended mode. A missing readout or unknown pump must be scored as unresolved. No actual apparatus or detection rate is claimed. Neither standard is derived solely from order counts. A fundamental metric with equal record statistics remains allowed.
