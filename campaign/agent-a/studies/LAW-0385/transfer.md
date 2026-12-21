# Curvature, particle propagation and competition

## An actual inverse on curved patches

The stable example deserves a separate calculation. Applying the direct-link amplitude formula to its individual edges would give zero since the first infrared moment vanishes. The inverse contains unbounded powers of the density. The following is an **exploratory numerical** check after finding the example. The homogeneous coordinates here are supplied for testing. They do not enter the separate [order reader](clocks.md).

Take $a(t)=(3t)^p$, $p=1,2$, source $t_0=1/3$, observer $2/3$. For Fourier wavenumber k in comoving coordinates, put $T=t-u$, $\beta=R/T$ where R is radial separation. The volume of the diamond is
$$ V=(\pi/24)T^4(1-\beta^2)^2 W,\quad
W=24\int_0^1\int_{-h}^h(h^2-y^2)[3u+3T(v+\beta y)]^{4p}dy\,dv,\quad h=\min(v,1-v).$$
This follows by a boost of the flat conformal diamond to its rest frame and integration over transverse disks. In particular $W=1$ for a unit constant profile. At $\beta=1$ the weight becomes $6v(1-v)$ after projection onto the null ray. The same volume appears in the two tests.

The strictly retarded kernel with integration in conformal time is
$$ L_k(t,u)=4\pi s a(u)^4 T^3\int_0^1 \beta^2 \operatorname{sinc}(kT\beta) f(sV)\,d\beta .$$
Here sinc uses radians. Solve $Y=L+L*Y$ by triangular substitution and compare $\ell Y(t,t_0)/[\sqrt s a(t_0)^4]$ with the retarded local impulse. This removes the contact at distinct epochs. The mean is justified at fixed s by the disjoint interiors of consecutive chain intervals and bounded-kernel Volterra summability. The local operator in the [universal curvature result](https://arxiv.org/abs/1510.04665) has curvature coefficient 1/2. In conformal variables the impulse obeys
$$\chi''+[k^2+2a''/a]\chi=0,\quad (\chi,\chi')_{t_0}=(0,1),\qquad G=\chi/(a(t)a(t_0)).$$
For the conformal scalar the $2a''/a$ term is absent. Radiation coincides. Matter does not.

|s|Radiation k=0|k=6|Matter k=0|k=6|
|---:|---:|---:|---:|---:|
|32000|.96022|.92907|.98020|1.02064|
|2²⁰|.99087|.99288|.99563|1.01694|
|2²⁴|.99612|.99760|.99851|1.00729|
|2²⁸|.99862|.99935|.99954|1.00276|

Entries are ratios to the **local half-curvature** target. At the last density the matter zero-mode amplitude is about .05925 versus .08333 for conformal coupling. The large relative difference survives the refinement and is a falsifier of identification with an unmodified conformal field. This concerns interior propagation. A conditional unit wavefront follows if the retarded inverses converge sufficiently to pass the wave equation to the limit as specified in [0384](../LAW-0384/selection.md). Two Fourier modes cannot prove that convergence, uniform stability on curved backgrounds or the wavefront coefficient.

[Code](curved.py) · [All refinements](curved.log). W is a finite polynomial, evaluated using 12-node Gauss quadrature on each half. Cut the far exponential tail only at $sV\ge100$, using the minimum W in the row for each source time. Integrate in beta using 48–88 nodes. The trapezoid error of order step squared vanishes for the interior convolution because each end kernel vanishes cubically. Its fourth-order error is the endpoint third-derivative difference times $-\Delta^4/720$. The code subtracts this term, moving the unknown end contribution to the diagonal. The first exploratory implementation using a fixed radial cutoff in flat units was badly underresolved in matter. The retained calculation rescales that window. Even then the 192-step matter result reaches millions at the highest density. At 768 versus 1536 steps the highest-density ratios differ by at most .00003. This is a resolution check and supplies no rigorous error bound.

## Model competition and predictions

[Protocol at 15630b4](https://github.com/prabhatg/no-time-physics/commit/15630b495b2c1dbb2393d0d608974b08b78442ad). The single universal exclusion forecast applied to **every** degree-five candidate. The specific stable point was selected after the search. The following are conditional model scores. They are not likelihoods of a laboratory observation.

|Model|Frozen stability prediction and result|Free shape count and penalty|Other tests|
|---|---|---|---|
|Sharp minimal BD|Fails, confirmed|0 and 0|Original growing pair|
|Smeared BD at fixed s|Fails, confirmed|0 and 0|Same mean, thinning ratio fixed|
|All degree four|Fails, confirmed|1 and 2|260 closed enclosures|
|Degree five outside loop|Fails, confirmed|2 and 4|At least one growing mode|
|Degree five on or inside|Fails, forecast refuted|2 and 4|No growth, spectral sign fails everywhere|
|Direct link with measured profile|Radiation and matter within .03 with all 32 present|0 and 0 shape coefficients|Passes radiation at three upper doses, fails matter at all doses. Uses an estimated function, external smoothing and additional records|

For inverse equations let $Z_d$ be prior expectation of the indicator of no growth. There is no infrared model below three. $Z_3=Z_4=0$, $Z_5$ lies between .00064166 and .00064174. With equal degree probabilities, conditioning on the requirement alone gives degree five all the surviving weight among degrees three through five. This use of a hard constraint has no power to distinguish degrees once particle positivity is imposed, since all then have zero evidence. A separate score $-2\log Z_d+2k$ gives approximately 18.70 for five, infinite for three and four. The added complexity charge is a convention and was not used to compute the Bayesian integral. Per-point pass scores are 4 in the loop and infinite outside. Thinning does not duplicate independent evidence.

For the direct reader the comparable observation is the absolute .03 mean threshold and no missing trials. Cost one per failed host-dose cell plus the frozen shape penalty gives 5 of 8 cells missed, or 1 of 2 at the highest dose. The exact miss count is a descriptive score. The profile has unpriced functional complexity. No common probabilistic observation was frozen for the equation inverse and the direct rule. Ranking these two scores against one another or importing torsion data as a wave likelihood would be unjustified.

## Matter and control checks

The mass probe in [trials.tsv](trials.tsv) is separate from the inverse above. For conformal coupling use $\chi''+4a^2\chi=0$ with unit initial derivative and zero position. Read $\chi/\Delta t$ with the reconstructed profile. The reference uses an adaptive ODE solver. At the largest dose, radiation gives .83627 [.83437,.83817] against .83803, matter .61492 [.60696,.62289] against .62438, with 32 and 27 readings within 5% respectively. The mass remains supplied.

On a charged field multiply each edge by a parallel transporter. Endpoint gauge conjugation commutes with every real scalar weight, the inverse and the Hermitian positive part. [Eight-site calculation](statistics.py) tests this under phases $e^{.7ij}$ at integer j. Arbitrary thinning of an order does not reconstruct deleted gauge paths. Path marks must be inherited. Gauge coupling values and dynamics remain free.

For the [oscillator control](../LAW-0384/physics.md) the canonical matrix is $\left(\begin{smallmatrix}\cos\theta&\sin\theta/\omega\\-\omega\sin\theta&\cos\theta\end{smallmatrix}\right)$. Recompute both orders at frequencies 1 and 2 with each phase $\pi/4$. From a unit initial momentum pulse both positions are .75. Momenta are −.50 and .25 and vacuum occupations are both 9/32. Interleave the two orders and reverse the ramp along with the plateaus. The momentum difference of .75 can fail. The test presupposes ordinary quantum mechanics, a phase reference and calibrated drive.
