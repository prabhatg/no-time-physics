# The angular failure is tied to a density ratio

[Background and matter](fluid/README.md) · [Symbolic checks](density.py) · [Verification](density.log) · [Lean statements](Surface.lean) · [Finite modes](band.md)

## Physical setup

Use the [parent action](../LAW-0237/center.md). With signature −+++ the kinetic weights of the two leaves and the hub are p,p,r=1−2p. Each link contributes its leaf volume times pM²m² times e₂(I−S)+a₃e₃(I−S)+a₄e₄(I−S), S the positive relative metric root. The complementary stress uses e₁+A e₂+B e₃ of the three remaining eigenvalues of S−I, A=−1−a₃, B=a₃+a₄. Matter is separately minimally coupled. [Formal algebra](polys/README.md) checks the polynomial conventions. The compact profile keeps the original p=.0086543123993, A=1, B=−1. The general argument below permits other coefficients.

Use a cold spherical source in its rest frame, with local to enclosed mean density ratio f and load T=2G∞M_body(<R)/(pm²R³). Take the weak decoupling limit at fixed T before the large-load limit. Assume the ordinary weak monopole plus local mass density dominates the visible curvature, the other curvatures are o(T), maps and inverses are regular, vector background vanishes and Einstein exchange is bounded at the tested direction. This excludes incoming radiation of comparable curvature and a relativistic pressure contribution. The angular and radial potential Hessians divided by T are 1 and 1+d ln T/d ln R=3f−2. A pressure-supported weak source is consistent to this order. A changing tide requires a fresh metric solution.

Let the time, radial and tangential map derivatives be 1+t, 1+s, 1+d, with Euclidean mixed element iλ in the first two axes. Define

    X=A+Bd, Y=A+Bt, J=1+2Ad+Bd², W=J+(t−d)X,
    H=d−t, P=s−d, c=−B, Δ=Y−X=cH.

Here P is a derivative difference, not pressure. In the [complementary minor formula](../LAW-0237/exterior/README.md) take U_ij=(1,−1,−1,−1)_i (0,3f−2,1,1)_j. Each ordered pair with i≠j leaves a 2×2 block L of the map perturbation. Weight 1+A tr L+B det L by U_ij for the background equation, and insert (A I+B adj L)/4 on the remaining axes for the quadratic form. The [exact sum](density.py) gives

    0 = 3f(2HX−J)+2c(λ²−HP),
    2D₀₀ = −3fX+cP,      2D_rr = −Δ,
    4D_ΩΩ = (1−3f)Δ−cP,  2D₀r = iBλ.

D is the leading Wick coefficient per unit T in the visible frame. Negative diagonal entries correspond to positive material-frame kinetic and spatial energy. The trace is −3fY/2 and recovers the vacuum zero. The mixed term matters for characteristics. Equality at leading order requires the omitted terms.

## Static screened branch

On the regular static, constant-lapse radial branch the integrated mass equation is T(2W−J)+O(1)=0. For a simple limiting root b=1+d and bounded logarithmic load derivative, implicit differentiation gives P=db/d ln R=O(1/T). Also λ=0. The healthy dense cold center requires X>0 and Δ>0. Thus, for any fixed 0<f<1/3, **the time and radial signs remain healthy but the angular sign fails**. The leading zero lies at f=1/3, or d ln M_body/d ln R=1. For f>1/3 all three leading signs pass. For B=0 there is no strictly positive leading cold stiffness. Neither f=0 nor f=1/3 is decided by this sign test.

For a purely tangential direction the leading leaf-frame imaginary rate squared per q² is (1−3f)Δ/(6fX). The static compact example at x=.997 has f=.2173661. To compare with the hub multiply the squared result by b²/a². The [local fluid calculation](fluid/README.md) includes the finite-load tensor response and gives .700263 for the rate divided by hub wave number. The previous .699858 used a slightly different material profile. These numbers concern a frozen local calculation.

## Can motion maintain healthy signs?

If c>0, temporal and angular energy together require Δ<3fY at strict leading order. Near vacuum the time and angular map derivatives must approach each other if Y is bounded. At any one event a shift can help. At A=1,B=−1, f=.06, d=0, H=.1, P=.1 and λ²=.082 the equation and the three strict diagonal signs hold. This is an instantaneous jet. It is not an integrated solution.

For the same interaction impose .05≤f≤.07 and .9≤b≤1.1 at a fixed weak visible radius. This includes the example near x=.9985. Then J=2−X²≥.79, X≤1.1, 2D_rr≤0 implies H≥0 and 4D_ΩΩ≤0 gives P≥(1−3f)H. Consequently

    λ² = HP+3fJ/2−3fHX ≥ .79H²−.231H+.05925 > .04.

For a spherical scalar map the angular eigenvalue is 1+d=1+∂_Rπ/R in displacement units. Mixed derivatives commute, giving |λ|=R|∂_τ b|. A smooth λ cannot switch sign while bounded away from zero. The width .2 in b is exhausted in less than R in light units. This local test does not require a prescribed lapse at a remote endpoint. [Lean](Surface.log) checks the inequalities, including a relaxed lower bound λ²>.03 for errors of .01 in both the displayed background equation and angular inequality. The derivative identity and duration integration are analytical. The perturbative errors in a real evolving atmosphere have not been bounded to .01.

This rules out a persistent rescue **within the stated box and leading curvature model**. Motion that changes the mass profile or leaves the interval, a material flow through the chosen radius, rapid gravitational evolution, or another vector sector could evade it. Evolution from center to an expanding exterior is still open. The [finite-band calculation](band.md) uses the static branch only.
