# T02 · How much causal structure does a scalar wave need?

Two intervals each have six interior events and nine comparable pairs. Applying the same scalar-propagation rule at coupling 1/2 gives **−1/4** on one and **+1/8** on the other. The receiver responds to the ordering of longer chains. Event count and a pair-density estimate cannot predict even the sign in this example.

## What was supplied

The model takes a source, a receiver, a partial order, and a dimensionless coupling a. Its response is half the sum of (−a)^k over chains with k interior events, including the direct chain. A signed retarded Green function describes linear response. The computation uses no timestamps or edge lengths. The random geometry is supplied by the intersection of two independent orders; it is a specific ensemble motivated by flat 1+1-dimensional spacetime. It describes causally related endpoints. A spacelike separation or four-dimensional dynamics would require a separate test. No laboratory data are used.

## Independent checks on the known continuum benchmark

For N=n, a chosen k-subset has probability 1/k! of appearing in increasing order under the second ordering. Its expected contribution therefore contains C(n,k)/k!. Summing gives the ordinary Laguerre polynomial L_n(a)/2. In a Poisson ensemble with mean ν, E[C(N,k)]=ν^k/k!, giving J₀(2√(aν))/2. With a=m²/(2ρ) and τ²=2ν/ρ this is the familiar retarded response J₀(mτ)/2 in a flat 1+1-dimensional timelike interval. Johnston's causal-set propagator supplies the law being tested. Neither the field rule nor the dimension was inferred from these data. [Johnston (2008)](https://arxiv.org/abs/0806.3083)

| Mean interior count | Coupling | Mean response | Continuum prediction | Difference in standard errors |
|---:|---:|---:|---:|---:|
| 12 | .015 | .41448 | .41397 | +.85 |
| 12 | .045 | .26576 | .26434 | +.95 |
| 48 | .015 | .20099 | .19984 | +1.31 |
| 48 | .045 | −.11827 | −.11941 | +.91 |
| 108 | .015 | −.03673 | −.03539 | −1.67 |
| 108 | .045 | −.17089 | −.17020 | −.50 |

The six cells use 4,800 distinct random intervals; the two strengths share each interval. All conditional and unconditional tests passed their frozen thresholds. The constant-response control 1/2 cannot produce the observed negative values.

## A finite obstruction

Enumerating all 720 second orders of six interior events yielded the largest gap among graphs with the same comparable-pair count at a=1/2. In the selected pair the histograms of chains with k=0,…,6 inner events were (1,6,9,7,2,0,0) and (1,6,9,0,0,0,0). The second response exceeds the first by (7a³−2a⁴)/2, exactly 3/8 at the test coupling. An independent recurrence and direct subset enumeration agreed on all 120 orders of five events. The counterexample tests a proposed summary of the order. A continuum interval describes the ensemble mean rather than each finite realization.

## Consequence for the theory

The calculation shows how one known relativistic field response can be evaluated without coordinate time on this class of event orders. Interpreting event counts as an interval with physical units requires a scale. The simultaneous rescaling m→s m, ρ→s²ρ leaves a and every generated response invariant while changing the assigned τ by 1/s. A material process that calibrates this scale independently and a dynamical rule that produces suitable orders remain open. The next comparison tests whether growth by randomly adding causal relations can reproduce the field after a single geometric calibration.
