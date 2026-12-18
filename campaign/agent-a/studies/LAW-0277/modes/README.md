# Is the unstable wave a physical charge perturbation?

**Independent mathematical audit.** The two amplitude fields alone miss the recoil associated with charge rearrangement. The full local evolution confirms the long-wave threshold on the broken branch. It also supplies two limitations. Small periodic volumes can remove the growing band, and the homogeneous calibration alone cannot set its growth time. Even a spatially uniform disturbance can grow near some transitions.

[Forecast](design.md) · [Algebra](Modes.lean) · [Axioms](Modes.log) · [Spectrum](spectrum.py) · [Checks](spectrum.log)

## Analytical derivation

Use the parent's action on a constant circular solution with angular velocity ω>0 in flat space. This is an exact matter calculation there and a frozen, local approximation in an expanding spacetime. Set X=R² and 0<X<Xc. Then s²=v²−g²X/λ and ω²=m²+g²s²+hX. For perturbations u=δs, r=δR, q=Rδθ put A=2λs², C=2hX, b=(2g²sR)², w=ω² and t=k². With s positive and exponent d the linear equations are

    (t+d²+A)u + √b r = 0
    √b u + (t+d²+C)r − 2ωd q = 0
    (t+d²)q + 2ωd r = 0.

Flipping s changes the mixing sign and leaves the spectrum invariant. The last row gives d δn=−Rt q, δn=R(dq+2ωr). Charge can move between cells. A spatially periodic nonzero mode has zero net charge perturbation, and a growing uniform mode conserves charge exactly to first order.

Writing y=d², SymPy verifies the determinant

    P(y)=(t+y)[(t+y+A)(t+y+C)−b]+4w y(t+y+A).

For t>0 divide by (t+y)(t+y+A). The resulting function

    F(y)=t+y+C−b/(t+y+A)+4w y/(t+y)

has derivative 1+b/(t+y+A)²+4wt/(t+y)². Each simple pole has negative residue. Hence there is one real root on each of the three intervals cut out by −t−A and −t. Neither pole is a root of P. Only the largest root can be positive. It is positive precisely when

    (t+A)(t+C)<b.

Consequently h≥g⁴/λ gives no exponential instability. Below this threshold the growing band is 0<t<[√((A−C)²+4b)−A−C]/2. A cutoff mode is marginal. At equality h=g⁴/λ the small-k low branch has y=−(A+C)t²/(4wA)+O(t³). Its gradient cost survives despite zero sound speed.

At t=0 the determinant is y[(y+A)(y+C+4w)−b]. The neutral phase mode leaves a separate test at fixed total charge. Exponential growth occurs exactly when A(C+4w)<b. Dividing the difference by A gives 4m²+4g²v²+6(h−g⁴/λ)X. Near Xc from below, its limit is negative if

    4(B/D)(n₀/nc)√(1+Q)>2+3Q,   Q=hXc/m².

Here nc=Xc√(m²+hXc). For the protocol values with h=0 this means n₀/nc>5/28. A presumed homogeneous minimum then already fails on a neighborhood of the transition. At Xc itself A and b vanish and one must return to the determinant. Zero roots may admit secular modes, so absence of exponential growth is the only stability conclusion.

## Physical size and rate

For h=0 and λ=g=v=m=1, X=.5, set p=t+y. A positive root satisfies y=p[1/(1+p)−p]/6. This concave function vanishes at both band edges in p. Its derivative never exceeds 1/6 for p≥0, so t increases monotonically. The unique maximum solves 2p(1+p)²=1. **Z3 certified** intervals in these mass units are

* 0.786151 < upper wave number < 0.786152
* 0.523156 < maximizing k < 0.523157
* 0.153178 < maximum d < 0.153179.

This gives over 153 inverse expansion times in rate units for a supplied H=.001. A static periodic cube of side 2π admits neither that wave nor any other growing wave. Doubling the side admits k=.5. At X=.9,m=.1,h=0 with λ=g=v=1, even the uniform mode grows, with numerical d²=.2918823. The raw file compares cubic roots to all six first-order exponents squared, including the stable controls, to absolute error below 10⁻⁷. No gravitational Jeans term enters.

**Exploratory rate bound.** For any y>0 root, the determinant implies 4w y<b. Since w≥g²s², this bounds d²<g²X≤4B/v². The equilibrium rescaling v→Lv, g→g/L, λ→λ/L⁴ with X,m,h fixed preserves B, Xc, ω and the energy and pressure of circular states. It drives this upper rate bound to zero as L grows. This rival ceases to follow a fast neutral radial minimum in an expanding background, because A also goes to zero. It rules out a rate inferred from equilibrium data alone. Testing actual fragmentation requires evolving the crossing, spatial gradients, Hubble damping, gravity and seed spectrum.

## Scope of verification

Lean checks the polynomial identities, necessary band condition, nonpositive real roots under the threshold inequality, recoil bound, nonvanishing cleared imaginary numerator off the real axis and a difference identity for monotonicity. Interlacing, the mode equations and the cosmological interpretation are analytical. Z3 uses exact real arithmetic for the edge, peak, box and uniform rival. No shared spectral evaluator was used. Run `bash replay.sh` or `bash replay.sh --skip-lean`.
