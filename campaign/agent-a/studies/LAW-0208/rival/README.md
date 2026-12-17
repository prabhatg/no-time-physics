# What do five spacelike readings say about radiation?

**Certified upper bound.** With e²=4π/137.036, the soft response alone limits the leading width of the m=1.99 state to less than .798% of its gap under the stated pole normalization. Four additional spacelike readings reduce that limit to **.008302% of the gap**. They leave the width and the constant contact unidentified. Adding the soft slope makes the lower bound positive within this model.

[Protocol](plan.md) · [Lean](Wide.lean) · [Rival spectra](read.log) · [Bounds](bounds.log) · [Slope follow-up](slope.md) · [Rivals with slope](rivals.log) · [Historical bracket after #451](sharp/README.md)

## Assumptions and readings

This independent attack uses only D(0)=65/16 and the four ratios in [LAW-0207](../../LAW-0207/density/bright.log) multiplied by the bare line. Their printed radii are enlarged in [read.py](read.py). The resulting intervals include the rounded-input recalculation at full induction. The current strength, mass scale, flat geometry and ℏ=c=1 are inputs. No emitted counts or metric data were used.

Allow D(Q)=C₀+∫dν(t)/(Q+t), with C₀≥0, t>0 and a positive measure. Equivalently use a positive measure μ=dν/t on finite t with C₀ at infinity. Then D(Q)=∫t/(Q+t)dμ, and D(0) is its total mass. The contact cannot radiate. Retain the [leading ordered two-vector decay functional](../../LAW-0206/width.md), the local Dirac triangle, independent final modes, and the continuous free inverse residue d from the fermion cut on [4,20]. Different vertices, higher orders and unknown source normalizations can alter the conclusion.

## Why the upper bound works

Write n=m², F(z)=2 asin²(√z/2) and v=t+u. Open pairs have v<n and λ=(n−v)²−4tu≥0. The Feynman triangle C(t,u) increases in each squared mass, and along a line of fixed v is convex by the reciprocal affine integrand. The denominators are positive even at the two endpoints (v,0),(0,v) because the argument subtracted from one is at most n/4. Thus

    F(n)/n = C(0,0) ≤ C(t,u) ≤ C(v,0) = [F(n)−F(v)]/(n−v).

The endpoint follows by integrating one Feynman parameter to a difference of logarithms and using the zero-mass triangle identity. Since F(v)≥v/2 and n≥.9 F(n) at these masses, λ^(3/2) C² is at most

    n F(n)² ∏_{z=t,u} (1−z/n)₊ (1−.45z/n)².

Here 1−x−y≤(1−x)(1−y) for nonnegative x,y. Conversely, for both t,u below n/4, λ≥n√[(n−4t)(n−4u)]. These pairs are open. Lower bound each positive fractional power on [0,1] by the first power. Set

    L(t)=t(1−4t/n)₊,   U(t)=t(1−t/n)₊(1−.45t/n)²,
    A=[e²/(2π²)]² n F(n)² / [64π m³ d (2−m)].

Both weight functions vanish at infinity. The resulting bounds on Γ/(2−m) are A(∫L dμ)² and A(∫U dμ)². Lean checks the finite summation and square implications. [Exact checks](guard.py) cover kinematic signs. The analytical extension uses nonnegative product integration.

Using U≤n/4 bounds the upper moment by nD(0)/4. The factor 4/(4+t) from D(0)−D(4) also gives an upper moment of n(1+n/4)[D(0)−D(4)]/4.

| Mass | Upper width/gap using D(0) | Using D(0), D(4) |
|---|---:|---:|
| 1.99 | .007979 | .000644 |
| 1.98 | .004930 | .000394 |
| 1.50 | .00005873 | .000002919 |

These inequalities are sufficient tests. No sharpness claim is made for the width.

## Exact alternatives and a sharp contact bound

Let x=t/(1+t), P(x)=∏[x+(1−x)q] for q=.25,1,4,16. The q=1 factor is one. The five readings become a linear system for moments of μ/P through degree four. Its exact determinant is 382725. To impose a node e, choose the monic quadratic B so (x−e)B is orthogonal to 1 and x. Use its two roots and e as the nodes, with masses from integrating their quadratic cardinal polynomials. Polynomial division by (x−e)B then gives equality of all moments through degree four. The interval solver certifies positivity and distinctness throughout the data boxes. The construction gives exact matches at any fixed input inside those boxes.

* **Maximum contact.** At e=1 the reading C₀ is about 3.263. The integral of [B(x)/B(1)]² against μ/P bounds this atom above because P(1)=1. The rule attains the bound. The two finite squared masses near .501 and 3.04 give Γ/gap about 8.9×10⁻⁶.
* **Zero contact.** At e=.001 the extra masses are near 1.083 and 944, giving about 1.32×10⁻⁸. D(64) is about 3.151 versus 3.285 in the first rule. Interfering amplitudes or derivative contacts are absent.
* **Missed positive lower bound.** In the e→0 limit the other two nodes stay above x=.5 and all static weights stay positive. Pairs of those two modes cannot radiate since both masses exceed one. Contributions involving e vanish with its residue. The endpoint itself is a limit, not a positive-mass realization. Conversely e→1 from below sends total propagating residue to infinity while preserving every reading. The contact upper bound therefore does not give a bound on the high-energy residue.

## An extra measurement changes the lower limit

**Exploratory certified extension.** Exact soft slope −D′(0)=257/16 holds for the two-mode reference with soft kinetic matching. This supplies the additional integral of (1−x)/x, giving six moments of μ/(xP). [Rivals](rivals.py) fix two endpoint nodes and use the same orthogonality construction for the remaining quadratic. They agree through degree five. Their widths are about 9.4×10⁻⁶ and 3.9×10⁻⁶ of the gap. One has zero contact and the other has a large contact. Requiring an independently measured upper mass, contact or timelike line would narrow the class.

For m=1.99 [linear optimization](lp.py) proposed polynomial envelopes on a mesh. [The verifier](bounds.py) uses fixed rational coefficients rounded outwards and exact real-root counts after clearing the positive denominators on each side of the threshold. The five-moment majorant for P U gives ∫U dμ<.410266. The six-moment minorant for xP L gives ∫L dμ>.00005013. In gap units the upper limit is .00008302 and, with the additional slope, the lower limit exceeds 1.239×10⁻¹². These tests concern positive spacelike data, without continuation across a cut. Arb also evaluates each explicit rival's width by the triangle primitive with monotone endpoint bounds. A preliminary sign error on the lower integration limit returned zero and failed the positivity assertion. It was corrected before the reported evaluations.

**Scope of the local terms.** If the readout can include unconstrained derivatives, fit a free positive pole by D_obs(Q)=W(Q)²/(Q+t) for a polynomial W taking values √[(Q+t)D(Q)] at the nodes. A derivative at zero can be interpolated too. A multiple of Q²∏(Q−q) changes W(−t) without changing those calibrations. Only polynomial contacts and a pole of residue W(−t)² remain after division. Arbitrary derivatives change what the source measures and invalidate the positive constant-only bound. This is an identifiability control, not a microscopic model of the conserved current.

Run `bash replay.sh` with the parent environment. The optimization is unnecessary for replay. The separate [historical width test](sharp/README.md) uses the old charge and old priors. All statements here concern synthetic probes.
