# One scalar can give two independent static responses

**A rank defect can exclude a single separable exchange channel. It cannot count fundamental fields.** In the following vacuum model one canonical free scalar produces a 5.33% error in a withheld force response, in the strict limit of infinitesimal source and target strengths. The isolated one-particle residue still factorizes. The absolute example signal is far below practical sensitivity.

[Plan](cutplan.md) · [Script](cut.py) · [Output](cut.log). Plan SHA-256 was 24ef9987c13ef67cb3455b2a20994fac58737f551e7eac448df9429cd88d438b. Run **python -B cut.py** with NumPy and SciPy. The last two checks extend the plan after scoring.

## Where factorization holds

For a nondegenerate stable mass eigenstate the residue of a two-point matrix is an outer product of vacuum-to-state matrix elements. Vertex corrections, charge running and composite structure at fixed exchanged momentum can change these overlaps. An isolated simple pole remains rank at most one. At zero temperature, with adiabatically switched sources, the static susceptibility also samples the spectral continuum. For point probes coupling to exactly the same local operator up to a multiplier, even a dressed propagator with a continuum leaves their response separable. Extra directions require different overlap ratios or different spectral weighting.

A sharp test uses a real scalar of mass $m>0$ in flat spacetime with $c=\hbar=1$. Couple stationary probes through Euclidean action increments $\epsilon_i\int dt\,O_i$ with

$$
O_i=g_i\phi+\frac{z_i}{2}:\!\phi^2\!:\, .
$$

Take the mixed derivative of the vacuum energy with respect to $\epsilon_i,\epsilon_j$ at zero. The linear-response limit here is in **external probe strength**. No coherent scalar background is needed. The quadratic vertex measures a change in fluctuations. For distinct points separated by $r$, Wick contraction gives

$$
V_{ij}(r)=-\int_{-\infty}^{\infty}dt\,\left(g_i g_jD(t,r)+\tfrac12 z_i z_j D(t,r)^2\right),
\quad D=\frac{m K_1(m\sqrt{r^2+t^2})}{4\pi^2\sqrt{r^2+t^2}}.
$$

The factor $1/2$ includes both identical contractions. The odd cross term vanishes. The second contribution is a two-particle cut, present even with no scalar self-interaction. With $x=mr$,

$$
V_{ij}=-g_i g_j\frac{e^{-x}}{4\pi r}
-z_i z_j\frac{F(x)}{64\pi^3 r^3},
\quad F(x)=2x K_1(2x)
=r^2\int_{2m}^{\infty}d\mu\,\sqrt{\mu^2-4m^2}\,e^{-\mu r}.
$$

The massless check gives $F(0)=1$. The two positive inward force kernels replace $e^{-x},F$ by $(1+x)e^{-x},G=3F+4x^2 K_0(2x)$ respectively, with one more inverse power of $r$. The script compares the spectral integral with the Euclidean bubble and independently differentiates the potential. All checks passed at relative tolerance $10^{-8}$. Normal ordering subtracts probe-local vacuum terms. Local counterterms at coincident points cannot remove this tail.

For any two targets and sources at the same separation the matrix has the form $C=a u^\top+b v^\top$. Its minor is $(a_1 b_2-a_2 b_1)(u_1 v_2-u_2 v_1)$. A two-particle continuum defeats the pole test only when both determinants are nonzero. With increasing separation the cut loses an extra exponential relative to the pole. A broad range scan can probe the predicted shape. At nonzero frequency the vacuum retarded kernel also has a continuum threshold at invariant mass $2m$.

## A composition-dependent counterexample

Adopt the approximate low-energy atomic charges of [Damour and Donoghue, equations 17–21](https://arxiv.org/pdf/1007.2790), with the same simplifying inputs as LAW-0374. For body mass $m_A$ let

$$
\frac{g_A}{m_A}=\frac{d}{M}Q_A,\qquad Q_A=\frac29+\frac79(Q_{\hat m}+Q_{\delta m}+Q_{m_e})_A,\qquad
\frac{z_A}{m_A}=\frac{E_A}{L^2},\qquad E_A=(Q_\alpha)_A .
$$

The linear direction represents fixed high-scale strong coupling and moving fermion masses, including the heavy-quark contribution to confinement. The low-energy electromagnetic slope is set to zero. Introduce a separate gauge-invariant quadratic photon coupling, for example $-\frac14[1-\phi^2/(2L^2)]F_{\mu\nu}F^{\mu\nu}$ in canonical photon units. At tree level $\delta\ln\alpha=\phi^2/(2L^2)$ about zero. The Coulomb and nucleon sensitivities provide $E_A$. These are matched low-energy choices with all other quadratic terms neglected. The two large-scale coefficients are independent. A completion needs to address operator mixing and the naturalness of the light mass. No claim of an allowed parameter region follows.

Take the ideal ratio of a fine-structure interval to an optical transition scaling as $\alpha^2$ after cancelling their common energy scale. Its effective $Q,E$ are $0,2$ after neglecting recoil and higher structure. This row responds to a change of the local vacuum variance. For force rows take differences of atomic charges. Use $M^{-2}=8\pi G_*$ and normalize signed inward excess acceleration differences by $G_*m_S/r^2$, clock changes $\delta\ln R$ by $-G_*m_S/r$. After dividing both by $2d^2$ the entries are

$$
C_{iS}=P_i Q_i Q_S+H B_i E_i E_S,\quad
H=\left(\frac{M}{4\pi r d L^2}\right)^2 .
$$

Here $(P_i,B_i)=((1+x)e^{-x},G)$ for force and $(e^{-x},F)$ for clocks. Source strengths use unperturbed masses. The benchmark has $M=2.435\times10^{18}$ GeV, $d=10^{-6}$, $L=30$ TeV and $1/m=1$ mm. The rows at 1 mm are

| Target | Silicon-28 source | Platinum-195 source |
|---|---:|---:|
| Be-9 minus Ti-48 | −0.0081541 | −0.0167552 |
| Ti-48 minus Pt-195 | −0.0094397 | −0.0204885 |
| Ideal frequency ratio | 1.93704 | 4.31970 |

Using just the three other force entries predicts $-0.0193970$ for Ti minus Pt against platinum. The fractional error relative to the generated value is 5.33%, exceeding the planned 1% cutoff. At 0.5 and 2 mm the errors are 1.11% and 18.70%. A large *fractional* error can occur when a differential entry is small. Both force and mixed minors were checked against the wedge formula. The pole alone and an aligned point-probe control both give rank one.

At 1 mm a 1 microgram platinum source gives approximately $-2.74\times10^{-27}$ m/s² differential acceleration and $-6.42\times10^{-45}$ fractional frequency shift in this point approximation. The dimensionless rescattering estimate $z_S/(4\pi R)$ is $8.4\times10^{-7}$ for a 50 micrometre effective radius. This is a size diagnostic. Extended-body integration, ordinary electromagnetic backgrounds, temperature, shielding, offsets, mechanical response and higher insertions would enter any actual apparatus. Classical terms with two insertions of one probe, such as $g_i^2 z_j$, drop out of the mixed density derivative. They can reappear around a nonzero operating point. A prescription that explicitly truncates to classical first-order scalar exchange excludes this quantum channel by construction.

## Two checks beyond the plan

**A common coupling scale.** Give each mass the local continuation $m_A(0)\exp(dQ_A\phi/M)$, keeping terms through quadratic order. This supplies $z_A/m_A=(dQ_A/M)^2$. LAW-0374 fixed slopes, leaving this curvature undetermined. The force formula replaces $E_A$ by $Q_A^2$ and $H$ by $[d/(4\pi Mr)]^2$. Each difference satisfies $\Delta(Q^2)=(Q_A+Q_B)\Delta Q$. Distinct pair sums and distinct source charges therefore produce a nonzero minor even in this one-scale example. At 1 mm the formal fractional deficit is $2.08\times10^{-81}$, evaluated by the factored determinant to avoid subtracting nearly equal products. This number just illustrates suppression within that term. Omitted physics can be vastly larger.

**Compositeness alone can distinguish spectral masses.** For disjoint spherical probes a Yukawa kernel of mass $\mu$ acquires one factor per end, given by the radial average of $\sinh(\mu R)/(\mu R)$, directly by the angular integral. A lone pole remains separable. For a continuum take two thin-shell radii $R_i$ at each end, with identical normalized couplings. At fixed separation define $f_i(\mu)=\sinh(\mu R_i)/(\mu R_i)$. A positive spectral weight gives the normalized potential matrix

$$
C_{ij}=\int f_i(\mu) f_j(\mu)\,d\nu(\mu),\qquad
\det C=\frac12\iint [f_1(\mu)f_2(\lambda)-f_2(\mu)f_1(\lambda)]^2\,d\nu(\mu)d\nu(\lambda).
$$

Different radii give a strictly positive determinant on an open continuum because the Taylor coefficients at order $\mu^2$ differ while both functions equal one at zero. Set $mr=1$, $R_i/r=0.10,0.25$. Use unit relative cut coefficient for this separate example, with weight $e^{-t}[\delta(t-1)+\mathbf{1}_{t\ge2}\sqrt{t^2-4}]dt$ for $t=\mu r$. The defect $\det C/(C_{11}C_{22})$ is 1.125%. Dividing by the known pole form factors preserves that defect. This case has matched shell radii across the two ends, so it does not model a composition swap at fixed shape.

## Prior results and interpretation

* [Charting the Fifth Force Landscape](https://arxiv.org/abs/2009.12399) gives the scalar spectral representation. [Bounding Quantum Dark Forces](https://arxiv.org/abs/1710.00850) treats quantum exchange via cuts. The two-particle potential here agrees with [Scalar-Mediated Quantum Forces Between Macroscopic Bodies and Interferometry, equation 4.5](https://arxiv.org/pdf/2203.01342). That work also treats the transition beyond dilute pairwise addition.
* [Hyperbolic form factors for Yukawa interactions, and applications to the Earth](https://arxiv.org/abs/2603.21275) addresses spherical Yukawa weighting. The benchmarks here apply established kernels to rank tests. They establish no new mediator or detection.
* The comparison needs fixed separations and spectroscopic models in a background metric. It cannot identify the origin of durations or lengths or rule out an equal-record fundamental metric.
