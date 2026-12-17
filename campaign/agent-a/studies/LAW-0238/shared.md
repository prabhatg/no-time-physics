# The stellar condition also limits the radiation past

[Additional challenge](bridge.md) · [Lean](Bridge.lean) · [Parameter checks](bridge.log) · [General early limit](early/README.md) · [Share and site scan](cosmo/README.md)

## One coefficient enters both tests

Write a,b for the hub/leaf time and space eigenvalues at a regular center, d=b−1, J=1+2Ad+Bd² and X=A+Bd. The regular dense [cold balance](../LAW-0237/center.md) gives J=2(b−a)X. Strict leading central health requires X>0 and B<0. The hub's cubic coefficient is therefore

    C = 1−2A+B = J−2bX+Bb² = Bb²−2aX < 0.

This is a short connection between two distinct settings of the same action. It uses neither the fitted p nor the early scalar normalization. The central input is a **limiting** balance at finite positive a,b. Approaching a singular map or permitting a vanishing leading eigenvalue changes the test.

For nonnegative pressure let θ=1+3P/ρ<2. Now (2−θ)C=(2−θ)Bb²+2X[(θ−1)b−a]. The strict sign follows whenever a≥(θ−1)b. Using the gradient requirement −B(b−a)>(θ−1)X extends this to 2a≥θ(θ−1)b. [Lean](Bridge.log) checks the first implication, [Z3](bridge.py) the stronger one. Pressure can evade both. The exact leading example b=1, a=.01, A=5/11, B=−.06 and θ=1.1 has J=1 and C>0 with both strict signs. It is an algebraic witness only.

## A finite cap before any high-frequency test

At a homogeneous event use y=1/b, L=A−B. Positive vector inertia requires

    q(y)=y²J=C y²+2L y+B > 0.

For B,C<0 the allowed positive scales lie strictly between two positive roots y₋=−B/(L+√(L²−CB)) and y₊=(L+√(L²−CB))/(−C). Here L is positive, and q(1)=1. The [radiation equations](early/README.md) give X₀=3H_hub²/m²=c Σ f(y_i), c=p/(1−2p), with

    f=C(y³−1)+3L(y²−1)+3B(y−1),
    g=3C(1−1/y)+3L(1−1/y²)+B(1−1/y³).

Since f′=3q and g′=3q/y⁴ both are increasing on the allowed interval. With identical links, no hub matter, a spatially flat dynamical branch and any nonnegative conserved radiation amounts, H_i=H_hub/y_i and

    H_i²/m² ≤ 2c f(y₊)/(3 y₋²),
    ρ_i/(pM²m²) ≤ 2c f(y₊)/y₋² + g(y₊).

The inequalities are deliberately loose. They use separate extrema for a numerator and denominator. They limit both leaves even if only one has radiation. They need no assumption about a clock epoch or a particular value of the conserved amount. [Arb calculations](bridge.log) at p=.0086543123993 give the following rounded upper bounds.

| A | B | Allowed y endpoints | H_i/m below | Density below |
|---:|---:|---|---:|---:|
| 1 | −1 | .292893, 1.707107 | .311108 | .947218 |
| .25 | −4 | .638410, 1.790161 | .171787 | .922608 |

The *existence* of a finite cap holds for each fixed 0<p<1/2. Its value changes with p. The sequence b=1, a=ε, A=1/[2(1−ε)], B=−ε has a strictly healthy cold balance for positive small ε but its vector interval opens towards both zero and infinity. The bounds grow without limit. No uniform density ceiling over the whole parameter plane follows. A different second link can have unbounded vector-allowed y. In that case the displayed two-link bound cannot be reused without enforcing the other Friedmann and conservation equations.

## Could a different potential fix cosmology?

Even abandoning the cold center, the independent [early calculation](early/README.md) finds that an unbounded radiation past in this identical-link family requires C>0. On such a regular branch with both radiation amounts positive the two rescaled gravitational scalar forms tend to K̂=2I+3zzᵀ and Ĝ=−K̂/15. Thus both squared speeds approach −1/15, conditional on the gravitational principal reduction. For an exactly empty second leaf the limits are −1/15 and −3/5. The finite sufficient sign box and the explicit trace-model root at H_leaf/m=.164643 are useful because a formally infinite temperature is outside any finite effective theory.

Adding radiation to the hub changes these equations. For A=B=0 with empty symmetric leaves the [hub calculation](cosmo/README.md) instead gives 3H_hub²/m²=3δ(1−δ)≤.75. The two clocks on independent material leaves have been removed. None of these arguments establishes the thermal history of our universe. A finite reheating density, a new phase, exchange of stress or additional fields require independent dynamics.
