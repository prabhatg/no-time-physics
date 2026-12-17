# What if a physical reservoir absorbs the fluctuations?

**CONDITIONAL exploratory rival.** The pure fluctuating vacuum violates conservation with separately conserved matter. [Before running this comparison](exchange-design.md), retain the same conditioned Gaussian paths on the prescribed reference cone and let pressureless matter absorb the exchange. This is a homogeneous conservation equation. Neither a microscopic current nor a covariant perturbation theory is established. No new amplitude or prior is fitted. Take the entire .3 matter budget as the generous limiting case, then reserve .05 for independently conserved matter. Applying the clock nulls requires ordinary matter to remain uncoupled.

## What changes mathematically?

**VERIFIED within this closure.** Use increasing $n=\ln(1+z)$, $y=e^{3n}$, and exchanging matter density $m$ in critical reference units with $m(0)=f$. Let $D$ denote the stochastic vacuum density with $D(0)=.69991$. Impose
$$
dm=3m\,dn-dD,\quad W(n)=\int_0^n e^{-3u}dD(u),\quad m=y(f-W).
$$
The residual after subtracting the *reference* dust and radiation is
$$
J=E^2-.3y-.00009e^{4n}=D-yW,\quad
J'=-3yW=3(J-D).
$$
The equations are valid by integration by parts for continuous D. Thus $J'(0)=0$, the residual starts with effective w=−1, and $J'$ can change sign. At positive physical matter, total E² increases with n. Positivity of the exchanging dust suffices for expansion given today's positive E. The chosen f changes the failure cut but leaves the expansion law on common survivors unchanged.

**VERIFIED new distinction.** In the conserved-dust model with imposed stochastic residual, $[E^2]=[D]$. Under exchange $[E^2]=0$, but $[(E^2)']/9=[D]$ since $J$ has finite variation. Here brackets are quadratic variation and the derivative is in n. An otherwise smooth canonical history has both zero. For a future **self-consistent** exchange model the [radial reconstruction](inversion.md) could therefore use the derivative bracket divided by nine in place of Q, with the same ideal-data limitations. This is a discriminator for stress transfer even with no direct variation in dimensionless constants.

## A finite-reservoir obstruction

**VERIFIED continuum probability on the reference cone.** The inverted action law gives W independent Gaussian increments in the deterministic clock
$$
t(n)=\frac{A^2}{9}\int_0^n e^{-6u}d(1/x(u)).
$$
The reflection principle gives the probability of strictly positive m throughout the window as $2\Phi(f/\sqrt t)-1$. The probability is independent of the constant value supplied for D today at fixed reference geometry. The probability of staying positive conditional on a data score is different. At z=2.33 [rational integration](reservoir.py) gives $2.64694<t/A^2<2.64835$. Integrate by parts to use $a_{\rm end}^6/x_{\rm end}-1/x_0+\int_{a_{\rm end}}^1 6a^5 da/x(a)$. Bound each reciprocal volume by endpoint monotonicity and evolve positive cone moments with upper and lower conformal steps. [Enclosures](reservoir.log).

| A | Positive through z=2.33, f=.30 | f=.25 |
|---|---:|---:|
| 1 | .14625–.14630 | .12209–.12213 |
| .5 | .28764–.28772 | .24134–.24141 |
| .08π | .53674–.53686 | .45896–.45907 |
| .16π | .28619–.28627 | .24010–.24017 |

**VERIFIED early-time limit.** With the prescribed matter-era scaling $x\propto a^6$ each log interval consumes comparable Brownian variance. With radiation $x\propto a^8$ the variance grows faster into the past. In either ideal extrapolation t diverges as a goes to zero, so a finite reservoir almost surely hits zero. This is a conditional obstruction to extending this particular Brownian law indefinitely. An initial slice, changing noise, smooth exchange or altered early cosmology changes the issue.

## The same trajectories with conservation imposed

**VERIFIED finite-grid comparison.** Regenerate the identical fixed-volume density samples, approximate W by endpoint-averaged $a^3$ against each density increment, and keep only positive exchanging matter and positive expansion. For lower and upper y values h,g with corresponding W values p,r, the change in J is $-(g-h)(gr+hp)/(g+h)$. This gives the discrete positivity implication as well. Score all six distances with the [same rule](data.md). Denominator 32768 per row, r=32. Each score count below means at least as good as flat Λ in this diagnostic.

| A | Original count | Exchange f=.30 | Exchange f=.25 | Both original and exchange f=.30 |
|---|---:|---:|---:|---:|
| 1 | 0 | 0 | 0 | 0 |
| .5 | 1 | 7 | 6 | 0 |
| .08π | 10 | 112 | 110 | 0 |
| .16π | 0 | 9 | 5 | 0 |

**CONDITIONAL implications.** At .08π the generous case gives 0.342% of launches at r=32, 97/32768 at r=128. All ten old winners at r=32 lose under exchange. The stochastic law for the vacuum alone cannot specify the probability of a distance fit. [Full grid and flags](exchange.log) · [matched code](exchange.py) · [packed decisions](exchange.b64) in the same format as the original with eight rows per run. The log's variance column is the discrete terminal W variance, followed by its sample estimate. The last two count columns concern positive J through .934 and an effective J peak there using the original three endpoints. Discrete positivity overestimates continuous survival; the table above the scores quantifies the physical continuum cut separately. A full calculation would couple the cone, energy exchange, matter growth, velocities and perturbation transfer before comparing with the CMB or the BAO ruler. This rival was added after the original score and is not an independently confirmed improvement.
