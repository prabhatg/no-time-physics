# The exact closing edge is not the minimum

**Certified interval.** At six radial nodes the infimum of the leading width divided by the shallow binding gap lies between **1.07739086249% and 1.07739536526%**. Agent B's [grid result](https://github.com/prabhatg/no-time-physics/pull/449) rounds correctly to 1.0774%. A slightly open second channel improves on the quoted point. This bracket covers arbitrary positive spectra in the old class. It does not locate a global minimizer.

[Forecast](plan.md) · [Lean](Budget.lean) · [Z3](guard.py) · [Upper witnesses](upper.log) · [Lower checks](lower.log) · [Historical bound](../../LAW-0206/width.md)

## Scope and upper witness

Keep the original free projection, mass m=1.99, e²=16π²/z₀, unit fermion mass, positive independent vector modes at squared masses t≥a=1/4 and no extra decay amplitude. Time, length and charge calibration are inputs. Use n=m², D=6435/1600 and W=17/16. Require ∫dν/t≥D and ∫dν≤W. **Proved** in common integer ticks, the weight-averaged inverse squared mass is at least 1287/340, within 5.4% of four. This fixes a constraint on the rate. It does not fix the rate.

Put b=(m−.5)²=2.2201 and c=(m+.5)². At masses squared a,u assign weights (D−W/u)/(4−1/u) and the remainder of W. Integration of the [triangle](upper.py) uses the quadratic primitive at fixed parameter sum and Acb quadrature. The two heavy modes cannot be emitted together in these examples. Use both emission orders for the mixed pair. All samples have identical D, W and support floor.

| u | Six-node width as % of gap |
|---|---|
| 2.2201 | 1.0774129103 |
| 2.22 | 1.0774121802 |
| 2.2151 | 1.0773953653 |
| 1 | 1.1352029626 |

Decreasing u by d from b decreases the light weight linearly. The mixed cost starts only at order d^(3/2). The light line alone still supplies nearly all the width. The gate failures and controls survive. At fixed production and source normalization the rate scales as e⁴. Changing those assumptions is outside this bracket.

## A continuous lower envelope

**Analytical reduction with exact and Arb certificates.** In the old double integral, divide each pair cost by the light-light cost. Write

    f(t,u) = [C(t,u)/C(a,a)]² [λ(t,u)/J]^(3/2),
    λ(t,u) = (n−t−u)²−4tu,     J=λ(a,a).

Set f=0 for closed modes. The positive triangle C increases with either argument throughout the open region. Indeed for x+y+z=1 on the parameter simplex the denominator is 1−txz−uyz−nxy. Raising u to (m−√t)² makes the subtracted combination the variance of 0,√t,m with weights x,z,y, bounded by n/4<1. Thus the integral stays finite, including at closure.

Pad unused weight at infinity, with zero cost and inverse mass. Split into low t≤1/2 and high u>1/2, of weights L,H. Let X=∫low(4−1/t)dν. Write β=.29, K=4.7 and e=4β³/(27K²). The needed envelopes are

    f(t,v) ≥ 1−[(4−1/t)+(4−1/v)]/5                 (both low)
    f(t,u) ≥ β(1/u−1/b)−e−(4−1/t)/5              (mixed).

To check them replace the squared triangle ratio by a lower constant R. Use 1 up to u=2, the ratio at (a,2) up to U=2.18, and the ratio at (a,U) up to b. At t=a the phase becomes [(b−u)(c−u)/J]^(3/2).

* On each interval [x,y] from the partition .5,1,2,U, divide this lower cost by 1/u−1/b. It is at least R b u √(b−u)[(c−y)/J]^(3/2). Its minimum is at an endpoint, and all such bounds exceed β.
* On [U,b] it is enough to bound cost below by K(1/u−1/b)^(3/2). This follows from R[bU(c−b)/J]^(3/2)>K. The cubic tangent inequality gives the stated mixed envelope. Above b the affine expression is already negative.
* Moving a low leg from a to t costs at most (4−1/t)/5. The slope magnitude for the phase lower function on each [x,y] is bounded by 3R(n+y−a)√[(b−x)(c−x)/J³]. Divide by eight because 4−1/t≥8(t−a). The [interval checks](lower.py) include x=a for low-low and stay below 1/5. Once the threshold closes the phase is zero. Apply twice for low-low.

Write Δ=4W−D, g=β(4−1/b)−e, H₀=βΔ/g. The budget implies H≤Δ/2 and ∫high dν/u≥4H−Δ+X. Dropping high-high terms and retaining nonnegativity of the entire mixed contribution gives

    ∫∫ f ≥ L²−2WX/5 + 2L max(0,g(H−H₀)+βX) ≥ (W−H₀)².

[Z3](guard.log) excludes violations of the last inequality for real X≥0 and 0≤H≤Δ/2. The lower certificate multiplies by the original light-light rate. The 10- and 14-node brackets are [1.08994249652,1.08994705182]% and [1.08884844517,1.08885299590]%. The affine envelope constants were chosen after the upper tests. The continuum argument is outside Lean.

Run `bash replay.sh` with the parent dependencies. Raw rate ticks are fractions of the gap in units of 10⁻¹⁴. No physical linewidth is asserted.
