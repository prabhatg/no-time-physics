# Selecting an interaction by its characteristics

## What is being assumed?

Work on a flat guide with a time coordinate t, position x, speed unit one and N real field amplitudes. Let $v=\partial_t\phi$, $w=\partial_x\phi$, and

$$X=(v^Tv-w^Tw)/2,\qquad Y=(v^Tv)(w^Tw)-(v^Tw)^2.$$

Choose the shift-symmetric Lorentz and O(N) invariant first-derivative class $\mathcal L=P(X,Y)$ with $P(0,0)=0,\ P_X(0,0)=1$. This excludes orientation-dependent terms, additional material tensors, dispersion and nonlocal kernels. Work on the regular vacuum branch. Assume sufficient smoothness for the derivatives used below, specifically three derivatives for the scalar simple-wave test and two continuous derivatives in spectral arguments up to the axes for the mixed test.

**Strong principle.** At every constant gradient in the tested neighborhood, both characteristic directions carry N independent polarizations with the same cone. The cone can depend on the gradient. This is stronger than stability, repeated determinant roots or common speed in an empty channel. It is weaker than keeping the original vacuum cone unchanged, the stronger premise explored in [LAW-0129](../LAW-0129/relativity.md). Common propagation in the weak field was the [LAW-0130](../LAW-0130/inertia.md) question.

**Result.** For N≥2 this selects, locally,

$$P_\kappa(X,Y)=\frac{1-\sqrt{1-2\kappa X-\kappa^2Y}}{\kappa},\qquad P_0=X.$$

The principle does not fix κ. Positive κ is selected for the example by a measured-in-model positive delay. The theorem allows the other sign locally. It does not establish the principle in nature.

## What one scalar can teach us

For one real field set $F(X)=P(X,0)$ and $A=F', B=F'', C=F'''$. The principal equation for a speed c and $z=cv+w$ is

$$H=(c^2-1)A+Bz^2=0.$$

In the first-order (v,w) system the corresponding direction is $(-c,1)$. A simple wave avoids local self-steepening if c is constant along that direction. For a simple root, implicit differentiation reduces the test to varying H with c fixed. On the characteristic,

$$(\partial_w-c\partial_v)H=3(1-c^2)Bz-Cz^3=(3B^2-AC)z^3/A.$$

Testing a family with nonzero z and extending by continuity gives $(A^{-2})''=0$. Normalization yields $A^{-2}=1-2\kappa X$, hence the square root at Y=0 or the free limit. This result concerns simple waves. Collisions, focusing and global regularity require separate arguments. See [Mukohyama, Namba and Watanabe](https://arxiv.org/abs/1605.06418). Scalar tests allow an arbitrary regular correction proportional to Y. Even the mixed linear response at rank one misses corrections proportional to Y².

## Two independent polarizations suffice

Use orthogonal gradients $v=\sqrt a\,e_1$, $w=\sqrt{-b}\,e_2$ for $a>0>b$. Put

$$h(a,b)=P((a+b)/2,-ab),\qquad p=h_a,\qquad q=h_b,\qquad A=(ap-bq)/(a-b)=P_X/2.$$

These states cover the physical invariant wedge locally. The eigenvalues are $X\pm\sqrt{X^2+Y}$. The principal matrix is the Hessian of P on variations $(-c\xi,\xi)$. Dividing it by two, its active block is

$$
\begin{pmatrix}
(p+2ah_{aa})c^2-A & c\sqrt{-ab}\,(2h_{ab}+P_Y)\\
c\sqrt{-ab}\,(2h_{ab}+P_Y)& Ac^2-(q+2bh_{bb})
\end{pmatrix}.
$$

[Direct differentiation](action.py) checks this for an arbitrary local two-jet. With a full N-dimensional kernel the entire block vanishes, including for N=2 where there is no spectator polarization. Since $P_Y=(p-q)/(a-b)$ and c is nonzero near vacuum,

$$2(a-b)h_{ab}=q-p,\qquad (p+2ah_{aa})(q+2bh_{bb})=A^2.$$

These are necessary identities, taken to the axes by continuity. At b=0 they give $(p+2ap_a)q=p^2$ and $2aq_a=q-p$. Consequently $(pq)_a=0$, and $pq=1/4$ there. Therefore $2ap_a=p(4p^2-1)$. The reciprocal $1/(4p^2)$ is $1-\kappa a$, including the constant solution. The other axis obeys the same law with b. The two constants coincide by spectral symmetry and regularity at zero, since $\kappa=2h_{aa}(0,0)/h_a(0,0)=P_{XX}(0,0)$. Thus even without a separate assumption on simple waves the axes are fixed.

**Uniqueness inside the rectangle.** Subtract the candidate $h_\kappa=(1-\sqrt{(1-\kappa a)(1-\kappa b)})/\kappa$ and call the difference R. Both axis values vanish. On a compact rectangle reaching the axes with regular square root let $M=\max|R_{ab}|$. Integration gives $|R_a|\le |b|M$ and $|R_b|\le aM$. The first identity then gives $2|R_{ab}|\le M$ away from the origin and hence everywhere by continuity. So M=0 and R is identically zero. The proof needs a tested rectangle, or overlapping regions for which the boundary data are known. It makes no assertion of global continuation across a singularity.

**Stability of this step.** If the residual in $2h_{ab}+(p-q)/(a-b)$ is uniformly bounded by δ and axis derivative errors are at most $\epsilon a,\epsilon|b|$ respectively, the same estimate gives $M\le\epsilon+\delta$. Exact axes give $|R|\le\delta Y$. This is a derivative-level budget. A finite grid of observed speeds does not provide it.

[Higher-dimensional sufficiency](bulk.md) gives the common principal matrix. On these two-gradient states $c^2=(1-\kappa a)/(1-\kappa b)$. The [480 bias rows](cones.csv) evaluate that formula. They represent no independent measurements.

## An explicit polarization split

Use $\kappa=2$ and add $2Y^2/9$. For rank-one gradients Y and its first gradient variation vanish. The correction therefore changes neither isolated scalar scattering nor the linearized equations about any aligned single-field state. At $a=1/4,\ b=-1/2$ the determinant model gives both positive speeds 1/2. For the rival the active block becomes

$$\begin{pmatrix}(25c^2-6)/12 & -\sqrt2 c/24\\-\sqrt2 c/24 &(6c^2-1)/12\end{pmatrix},\qquad
\det=\frac{25}{24}(c^2-1/4)(c^2-4/25).$$

The rival has speeds **1/2 and 2/5**, with positive time coefficients there. It is a local counterexample. An arbitrary finite list of piecewise-constant invariant states can itself be protected by multiplying a Y² perturbation by $\prod_i[(X-X_i)^2+(Y-Y_i)^2]^2$. All sampled second jets and flux jumps still agree while other backgrounds may differ. Functional uniqueness comes from a uniform principle.

## Relation to established results

The determinant form and common propagation of multi-field DBI modes are established topics, including [Langlois et al.](https://arxiv.org/abs/0806.0336). [Russo and Townsend](https://arxiv.org/abs/2211.10689) analyze the corresponding electromagnetic no-birefringence question. [Ferko, Smith and Tartaglino-Mazzucchelli](https://arxiv.org/abs/2301.10411) connect stress flows and polarization constraints and discuss scalar analogues. Here the practical results are an explicit axis-to-interior proof, a test of how far it transfers, and concrete failures of limited measurements. No priority claim is made.
