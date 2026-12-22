# A common restoring force for two gauge orbits

## Hypothesis before the running

The [public specification](https://github.com/prabhatg/no-time-physics/commit/c9c586eb089badcd7090af02758ab4d83e0dd76b) fixes the mechanism and priors. The proton limit and analogous historical fits were known. This is a new hypothesis for this project with a retrospective test. The idea is to measure distance from a vacuum in canonical **field space**. For each symmetry-breaking stage the quadratic energy of a physical heavy displacement is half its squared distance times the lightest broken vector mass squared times one common stiffness κ². The radial force constant per unit vector mass squared is therefore identical at the two stages. This postulate collapses many unknown scalar mass ratios to one. The precise one-loop consequence below would be lost under generic separate curvatures. Gauge invariance alone does not imply it.

Use a four-dimensional, Lorentz-invariant effective Lagrangian with canonical Yang–Mills and scalar kinetic terms, three Weyl 16s, real adjoint A, complex 126 B (conjugation by convention), real vector H and effective Yukawas. Use ordinary local time evolution in a flat (−,+,+,+) background and a spatially uniform vacuum before electroweak breaking. The action includes the following local potential.

* Choose a point p with A a skew rotation of equal magnitude on n planes and zero on the others. For n=3 it points along B−L, for n=2 along right isospin, with a permutation of axes. Take B in the conventional neutral right direction, of weight (1,1,1,−1,−1) up to conjugation, and H=0. The [0407 construction](../LAW-0407/theorems.md) gives the singlet. Magnitudes are chosen to give the two fitted vector scales. No value of a scale follows from a count.
* Let G=Spin(10), K the stabilizer at p. In a tube about the compact orbit Gp, use the unique nearest orbit point gp and write the fields as $g(p+\eta)$ with η normal to Gp. Any ambiguity in g is in K. A K-invariant quadratic form on the slice defines a gauge-invariant potential throughout this tube. This uses the ordinary tubular neighborhood theorem, not a new gauge principle.
* In the upper-stage normal space retain the unbroken-generator components of A, the colored components of H and the upper parts of B. In the lower-stage space retain the physical normals in the surviving B representation. H also has a light subspace. At small nonzero hierarchy ratio, project those subspaces onto the full normal space and use the isometry $F(F^\dagger F)^{-1/2}$ of the projection F. This prescription is K-equivariant. To see invertibility, project a putative pure gauge displacement onto A. The chosen normal has no broken A tangent, so its generator must already stabilize A. Its remaining B displacement lies in the lower tangent and is orthogonal to the lower normals. The kernel is zero, and the dimension count below gives surjectivity.
* With the transported orthogonal projectors, take
$$
V=\frac{\kappa^2}{2}\left(M_U^2\|P_U\eta\|^2+M_I^2\|P_I\eta\|^2\right)
+\frac{m_h^2}2\|P_h\eta\|^2+\lambda\|\eta\|^4 .
$$
Here $m_h^2>0$ is the small symmetric-phase matching mass and $\lambda>0$. Gauge directions are flat, every physical curvature is positive. A smooth invariant cutoff equal to one near the orbit can interpolate to a positive coercive potential away from it. That extension has no effect on the Hessian. Independent positive coefficients for each irreducible parent block define the free rival. This is a construction of a **locally stable renormalized effective potential** with the stated spectrum. It imposes quadratic coefficients as matching conditions. It does not establish radiative naturalness, a renormalizable completion, a thermal history or a single stable trajectory to infinite energy. The Wilson coefficients that maintain the hierarchy are supplied. The gauge sign above the heavy multiplets is the one-loop coefficient of the stated propagating field content. An EFT alone cannot certify full ultraviolet asymptotic freedom.

## What passes the gate

The ordinary renormalizable tree adjoint gives opposite signs for the color octet and weak triplet squared masses along both axes, except at a flat tuning. That tree realization **fails**. [Bertolini, Di Luzio and Malinský](https://arxiv.org/abs/0912.1796) explain how quantum corrections can change the result. [Jarkovská et al., Table V](https://arxiv.org/pdf/2109.06784#page=31) give examples in the 45 + 126 sector. The [complex-10 study](https://arxiv.org/abs/2304.14227) raises further obstacles. None establishes the full frozen scalar spectrum. The predictions here apply only to the local effective action above. The [independent vacuum review](vac408.md) also gives a polynomial adjoint control.

|Chain|Broken real generators at U and I|Physical real scalars at U and I|Light|Gauge gate|
|---|---|---|---:|---|
|3221|30 and 3|267 and 3|4|Pass|
|421|26 and 7|257 and 13|4|Pass|

Both add to 307 field coordinates including Goldstones. The 45, complex 126 and real 10 give $S=8+2(35)+1=79$ and $b_0=(152-79)/6=73/6$. Gauge boson masses from adjoint roots have relative magnitudes 1 on the 24 mixed roots and 2 on 6 or 2 additional roots. The mixed roots carry both dimension-six mediators. B shifts upper masses only at relative order $(M_I/M_U)^2$ up to coupling factors. At the lower step define MI by the charged broken vectors. Neutral heavy vectors have zero SM trace. In a convention with canonical complex B of norm v, a generator T has mass squared $2g^2\|T B\|^2$. For the extremal symmetric tensor the charged-root matrix element has norm $v/\sqrt2$, so $M_I=g_{\rm broken}v$ to leading order. A neutral combination along charges q has mass squared $2v^2\sum_j g_j^2 q_j^2$. For the two chains the squared charges are (1,3/2) under R and normalized B−L. The reference $M_N=M_I$ specifies a Yukawa, not the exact equality of v and MI.

**Symmetry correction to the premise.** [B #866](https://github.com/prabhatg/no-time-physics/pull/866) correctly identifies the residual gauge matter parity. An external reflection on B is distinct. The diagonal order-four operation of 0407 forbids the ordinary Majorana Yukawa. For this LAW we drop the external reflection and retain the gauge sign, which permits $16\,16\,\overline{126}$. Its neutral VEV can yield $M_N$. If such a Majorana mass is present without a further charged compensator, the residual continuous generator requires $2(3r-3d)=0$, fixing r=d and the neutral neutron. Gauging an abstract Spin(10) alone does not choose the 0406 subgroup.

## Running and a new cancellation to test

Use [inputs.tsv](inputs.tsv), GUT-normalized hypercharge, $A=\alpha^{-1}$ and $t=\ln(\mu/M_Z)/(2\pi)$. The gauge equation is
$$
dA_i/dt=-b_i-\sum_j B_{ij}/(4\pi A_j).
$$
Three independent Gaussian summary errors follow 0407, with its caveat that the weak angle is partly derived from other inputs. No new electroweak fit. See [gauge audit](gauge408.md) and [exact rational traces](coeff408.log). The SM coefficients are in [flow.py](flow.py). Project R and normalized B−L or SU(4) with weights 3/5 and 2/5. Use the convention
$$
A_{\rm low}=P A_{\rm high}
-\frac{\sum_V T_V(1-21\ln(M_V/\mu))+\sum_S T_S\ln(M_S/\mu)}{12\pi}.
$$
Here V includes eaten scalars, S counts real physical scalars and P is the identity embedding at the upper step. Threshold vectors are already in the lower group's normalization. See [Jarkovská et al., App. A](https://arxiv.org/pdf/2304.14227#page=28). The lower charged multiplet is the doubly charged singlet or the color sextet with absolute hypercharge 4/3. The exact upper multiplet list is the lr and four arrays in [coeff408.py](coeff408.py). These include repeated equivalent copies separately. The free model has 16+2 or 10+2 log ratios including gauge-invisible singlets. Normalized integrals automatically cancel directions carrying no information.

**Consequence of sharing κ.** Sum the projected scalar traces after both breakings. They are identical for both chains,
$$
S_{\rm proj}=(79,79,79)-(3/5,1,0)-(8,6,5)=(352/5,72,74).
$$
The first subtraction removes the light doublet and the second the broken gauge generators. A common threshold shift mostly moves the unified coupling. In the differences 12 and 23 only −8/5 and −2 remain. Let $x,y$ be the lower and upper log intervals divided by $2\pi$. Subtract threshold offsets from measured inverse couplings before taking differences. The one-loop coefficient rows on $(x,y)$ are $(109/15,58/15),(23/6,23/6)$ for 3221 and $(109/15,19/5),(23/6,13/2)$ for 421. Inversion gives
$$
\partial\ln M_U/\partial\ln\kappa=-2/23\quad (3221),\qquad -2/35\quad (421).
$$
Thus even doubling all scalar ratios has little effect. [Endpoint integrations](controls.log) test this at two loops. The equality and slopes are scoped consequences, not a derivation of κ.

[Lean](Work.lean) proves the two exact rational inversions, arithmetic of the index and projected trace, positive quadratic form implications, Majorana condition and fourth-power identity. [Z3](vacuum.log) checks the slopes, sign and symmetry inequalities after reduction. Representation decompositions, differential equations and the geometric construction are outside Lean.

## Numerical verification

The solver alternates the two integral equations in x,y and the common inverse coupling. Each path uses 32 Simpson subintervals, twelve iterations, update tolerance 10⁻⁸. A separate DOP853 integration and root solve checks central results. The relative scale differences there are below 10⁻⁶. [Flow log](flow.log) includes one-loop, 16/32/64 steps and two **different** literature spectra.

With [Meloni, Ohlsson and Pernow, Eqs. 4–6 and Table II](https://arxiv.org/pdf/1911.11411#page=5), tree matching and their rounded inputs (59.0,29.6,8.50), the reference 3221 calculation gives (1.477×10¹⁰,5.271×10¹⁵) GeV versus (1.57×10¹⁰,5.18×10¹⁵). Reference 421 gives (1.493×10¹¹,2.688×10¹⁴) versus (1.57×10¹¹,2.69×10¹⁴). The largest discrepancy is 5.95% at MI. A diagnostic fit of **one pair** of inverse couplings inside their rounding bins gives (59.00734,29.58250) and reproduces all four within .18%. Rounding can explain the discrepancy. The paper's hidden precision is unknown. This diagnostic does not enter our forecasts.
