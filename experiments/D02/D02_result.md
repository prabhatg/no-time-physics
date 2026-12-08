# D02 · A volume-sensitive material probe predicts another field and a radar reading within a specified family

One calibrated massive-field response distinguished three geometries that assigned exactly the same causal order to the labeled events. Using those data and a one-parameter deformation family, the reader predicted when a second massive field would change sign and predicted a separate two-way radar distance. **The largest held-out response error was 0.00258 and the largest distance error was 0.00106** in reference-interval units at the higher density. A family with two independent deformations admitted identical first-probe responses and a **13.51% difference** in a spatial reading. In this test, matter adds information because its coupling to local physical volume is supplied. The event order by itself remains unchanged.

## What the apparatus and reader each know

D01 compared differently embedded copies of the same strict order and found that identical event counts could represent different physical intervals. T02 tested a retarded scalar response on an unweighted causal order. D02 combines those questions in flat 1+1 dimensions. The original random events are Poisson-uniform in a unit square of null coordinates u,v. For the same labeled events, each hidden world places them at (Fθ(u), Fθ(v)), with Fθ(s)=(1−θ)s+θs². Its reference endpoints remain (0,0) and (1,1), and their timelike separation remains one. The individual geometries are all flat in their assigned physical coordinates. A change in the assignment of physical intervals and material couplings to fixed labels distinguishes the worlds; simply rewriting a fixed experiment in different coordinates would preserve its readings. At θ=1 the derivative vanishes at the square's lower boundaries; sampled ordinary events lie in its open interior.

For each interior event the apparatus uses the independently stipulated retarded amplitude factor `−m² Jθ/(4λ)`, where Jθ=Fθ′(u)Fθ′(v) and λ is the Poisson intensity in the original unit square. The background points have different physical volume per event in different worlds. The reader gets a single first-field ensemble mean, anonymous past/future counts and reference interval, the two constant probe masses 6 and 6.75, and the declared common-axis one-parameter family. It never receives event coordinates, pointwise volume weights, true θ, second-field returns or radar phase during fitting. The spacelike targets and calibration field use different pairs of markers. A comoving mirror and emitter with a separately supplied angular clock frequency 3 generate the radar oracle.

## How scale enters the matter response

Multiply the signed factors along each increasing event chain, sum over chains and include the direct amplitude 1/2 as in the established causal-set retarded-propagator benchmark. In the Poisson mean, the ordered k-event integrals separate into two one-dimensional ordered integrals. Each is its interval's transformed null extent to power k divided by k!. Thus the mean response is `½ Σ (−m² ΔF(u)ΔF(v)/4)^k/(k!)² = ½ J₀(mτ)` for a timelike pair. This is a signed linear response and can be negative. The code compares its weighted chain recurrence with a dense linear system on the same events; the largest difference was 4.5×10⁻¹⁶. Separate numerical angular integration reproduced the continuum Bessel values. No physical measurements were used. [Johnston, Particle propagators on discrete spacetime](https://arxiv.org/abs/0806.3083)

For the interval predictor let D be D01's signed squared interval before deformation. Timelike gives positive D and spacelike gives negative D. Let Pᵢ and Gᵢ denote the fractions of ordinary reference events in each endpoint's past and future. In the homogeneous square Pᵢ=uᵢvᵢ and Sᵢ=1+Pᵢ−Gᵢ=uᵢ+vᵢ in the population. The deformed signed square is

    Dθ = D [(1−θ)² + θ(1−θ)(S₁+S₂) + θ²(2P₁+2P₂−D)].

This follows by factoring each difference Fθ(b)−Fθ(a) and using `(u₁+u₂)(v₁+v₂)=2P₁+2P₂−D`. The estimator takes sample means of the endpoint moments across the designated graphs. The first field is monotone in θ over the calibrated interval and Bessel branch. The reader freezes the fitted θ, uses Dθ at a new timelike pair for the second field, then uses √(−Dθ) at a different spacelike pair for the radar forecast. In the independent radar calculation the evaluator transforms both endpoints to their common simultaneity frame and intersects an outbound and a return null ray with comoving observer and mirror worldlines. The recorded two clock quadratures have phase 3 times the round-trip proper time. The adapted apparatus is given; its complete dynamics has not been derived from a bare ordering.

## Frozen results

At each of two densities we used 240 independent calibration graphs and 240 new graphs for the second field and space. All three hidden worlds shared each realization; the test and calibration sets were disjoint. The table gives the higher-density results, with 2048 expected ordinary reference events.

| True θ | First-field mean | Fitted θ | Held field predicted | Held field observed | Radar distance predicted | Radar distance oracle |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | .20566 | 0* | +.06349 | +.06300 | .18105 | .18000 |
| .5 | .26509 | .49675 | −.03015 | −.03178 | .20611 | .20517 |
| 1 | .32155 | .99293 | −.10780 | −.11037 | .23106 | .23029 |

*The noisy flat calibration was beyond the constrained fit at the lower endpoint and yielded θ=0. The same clipping occurred in the lower-density flat run. A paired bootstrap of calibration graphs at θ=.5 gave .49035–.50244 for the central 95% of the fitted values. There is no claim of single-realization identification. At the higher density the mean-readout standard errors of the held field were .00135–.00152. All 16 preregistered performance comparisons and 22 implementation and degeneracy checks passed. The maximum two-quadrature radar error was .00633. The lower-density results, including deviations and clipping flags, are in the summary table CSV.

## Where the inference fails

- A massless timelike response is exactly 1/2. Giving a massive field the same weight per event in all embeddings likewise preserves every finite response. The observation that distinguishes the worlds is their matter sensitivity to physical volume at known mass.
- Covary the local mass as m/√Jθ. Every weighted chain is then unchanged. Similarly, a global doubling of all lengths and times combined with halving all mass and frequency calibrations preserves mτ and the radar phase. These are explicit alternative physical assignments and the expected unit-scale covariance.
- The one-parameter hypothesis is essential. The equally monotone alternative α=.75 and β=.0645161 on the u and v axes has the same calibration response .264416595 as the symmetric (.5,.5) model to floating-point precision. Both share the order and reference interval. Their held field responses are −.01355 and −.02820, and the additional spacelike target gives .15253 and .17636, respectively. The targeted measurement can test this ambiguity. One scalar calibration cannot generally determine the physical volume assignment throughout a causal graph.

The result tests whether event relations plus one calibrated material response suffice *within this family*. It does not derive the universal mass scale, conformal-volume weight, apparatus worldlines or dimension. A physical account of why independent matter species couple to a common emergent measure remains open.

[Protocol](D02_preregistration.md) · [Field and radar readings](summary.csv) · [Raw synthetic observations](observations.csv) · [Counterexample](two_parameter_counterexample.csv) · [Figure](D02_matter_and_radar.png) · [Replay](README.md)
