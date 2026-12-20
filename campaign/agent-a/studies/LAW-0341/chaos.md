# Independent audit of the noise beyond the linear Poisson term

## Result

Use the same Poisson order for the detector, source and all interval counts. Use the [minimal four-dimensional layer weights](../LAW-0340/four.md). In flat spacetime let $ρ=\ell^{-4}$, $ε=(\ell/k)^4$, $R=L/k$, $0<\ell\le k\le L$, and $\beta=4/\sqrt6$. Take deterministic profiles with $|f|\le1$, $|g|\le L^{-4}$, each supported on four-volume at most $L^4$. For every relevant source-detector pair require null extent $v=\Delta t+|\Delta\mathbf{x}|\le L$, in units of unit light speed. The supports can overlap.

Write $\eta$ for the random counting measure and $S=L^2ρ^{-1}\sum_{x\in\eta} g(x) Bf(x)$. With $D_z S=S(\eta+\delta_z)-S(\eta)$, define the centered remainder

$$
Y=S-\mathbb E S-\int (\mathbb E D_z S)(\eta(dz)-ρ\,dz).
$$

The following bounds hold simultaneously, including the prefactor β.

$$
\begin{aligned}
\operatorname{SD}(Y)&\le12000\, ε R^2,\\
\operatorname{SD}(Y)&\le200000\, ε R\sqrt{1+\log R},\\
\operatorname{SD}(Y)&\le500000\, ε R\qquad (1\le R\le10^{19}).
\end{aligned}
$$

At $\ell=5.39\times10^{-36}$ m and $k=10^{-19}$ m the last bound gives **less than $4.23\times10^{-41}$** throughout $k\le L\le1$ m. Even the first estimate gives less than $1.02\times10^{-23}$. This is a bound on the part left **after** subtracting the complete linear fluctuation. It does not bound that linear term, which includes both endpoint sampling and disturbed interval counts. The exact variance decomposition is

$$
\operatorname{Var} S=ρ\int |\mathbb E D_z S|^2\,dz+\operatorname{Var}Y .
$$

Indeed, insertion into a Poisson integral gives the covariance of S with any centered linear score of deterministic integrand h as $ρ\int (\mathbb E D_z S) h(z)dz$. The integrand used above therefore gives the orthogonal projection. No experimental subtraction of an unobserved field is assumed.

## 1. Removing the first fluctuation

The [Poisson add-one bound](../LAW-0339/remote.md) applied twice gives

$$
\mathbb E|Y|^2 \le ρ\int \operatorname{Var}(D_z S)\,dz
\le ρ^2\iint\mathbb E|D_wD_z S|^2\,dz\,dw .
$$

The first step uses $D_zY=D_zS-\mathbb E D_z S$. The local diagonal of B contributes only a linear score and disappears. Put $G=L^4g$ and write the remaining pair score explicitly,

$$
S_{\rm pair}=\frac{\beta}{ρ k^2 L^2}\sum_{x,y\in\eta:\ y\prec x}G(x)f(y)\,ε c(N_{xy}),\quad
c(n)=\mathbb E b_{\mathrm{Binomial}(n,ε)},\quad b=(1,-9,16,-8,0,\dots).
$$

Here $N_{xy}$ counts the open interval $I_{xy}$ and the binomial expectation is a deterministic polynomial weight. For $j=0,1,2$, forward differences obey

$$
|\Delta^j c(n)|\le M_j ε^j(1-ε/2)^n,\qquad
M_j=\max_i 2^i |\Delta^j b_i|=(64,96,128)_j.
$$

This follows by conditioning on the j extra Bernoulli draws, then using $\mathbb E 2^{-\mathrm{Binomial}(n,ε)}=(1-ε/2)^n$. The detector and source bounds allow all marks to be replaced by one on their supports for the absolute estimates. For finite-volume supports with unbounded extent one may first truncate the supports, including the full intervening intervals between retained sites, and pass to the limit in mean square. The absolute score is bounded by a constant times the product of the two support counts plus the diagonal count.

Use displacement d directed from source to detector, $u=\Delta t-|\Delta\mathbf{x}|$, $v=\Delta t+|\Delta\mathbf{x}|$, $\tau=\sqrt{uv}$, $V(d)=\alpha \tau^4$ with $\alpha=\pi/24$, $s=V/k^4$ and $W(d)=e^{-s/4}$. Integrate only over the causal region $0\le u\le v\le L$. For any pair of intervals, even if overlapping, the expectation of the product of the two count envelopes is at most $W(d)W(d')$. To see this, square one envelope and use the Poisson generating function with $1-(1-ε/2)^2\ge ε/2$. Apply Cauchy–Schwarz to the two envelopes. Extra inserted anchors in either interval can only decrease the envelope. This is why no independence assumption for overlapping intervals is needed.

The basic integral estimate for $j\ge0$ is

$$
\int V(d)^j e^{-c s}\,d^4d\le A_j(c) k^{4j+2} L^2,\qquad
A_j(c)=\frac{\pi\,\Gamma(j+1/2)}{8\sqrt\alpha\, c^{j+1/2}} .
$$

Use angular integration $d^4d=(\pi/2)(v-u)^2du\,dv$ for radial integrands, bound $v-u\le v$ and extend the u integral to infinity. Below $A_j$ without argument means $A_j(1/4)$, so $A_0<3.85$, $A_1<7.70$ and $A_2<46.18$.

## 2. The three types of second difference

The two inserted points are distinct almost everywhere. In the second difference there are exactly three types of terms.

* **Two new endpoints.** Either orientation gives one direct weight $ε c$ if the endpoints are comparable.
* **One new endpoint and one interior point.** Choose which new point is the endpoint and which role it takes. Each of the four possibilities sums $ε\Delta c$ over one old endpoint, with the other inserted point in the interval.
* **Two interior points.** Sum $ε\Delta^2 c$ over old pairs with both new points in their interval.

Use the triangle inequality over these assignments in the joint mean-square norm over z,w and the order. The factor ρ outside that norm cancels the $ρ^{-1}$ in the score. Define the following integrals with all old and new endpoint restrictions understood. With a fixed endpoint x write

$$
T_x(z)=\int_{y:z\in I_{xy}} W(x-y)dy .
$$

The reflected expression applies if the fixed endpoint is the earlier site. Let $J_1$ denote an upper bound on the integral $\int dz\,T_x(z)^2$ uniform in x. Let $J_2$ bound

$$
\int dy\,dy'\, W(x-y)W(x-y')|I_{xy}\cap I_{xy'}|^2
$$

uniformly for a shared endpoint, including reflected orientations. Opposite orientations at the shared endpoint give zero intersection. Finally put

$$
J_3=\int dx\,dy\,dx'\,dy'\,W(x-y)W(x'-y')|I_{xy}\cap I_{x'y'}|^2
$$

for pairs with all four endpoints integrated over their respective supports.

Dividing the SD bound by $|\beta|/(k^2L^2)$, the contributions just described are bounded by

$$
\begin{aligned}
P&=2M_0 ε\sqrt{L^4 A_0 k^2L^2},\\
Q&=4M_1 ε^2\sqrt{ρ L^4 A_1 k^6L^2+ρ^2 L^4J_1},\\
U&=M_2 ε^3\sqrt{ρ^2 L^4 A_2 k^{10}L^2+4ρ^3 L^4J_2+ρ^4J_3}.
\end{aligned}
$$

For Q, squaring gives a shared old endpoint with one interval volume from the inserted interior point, or two distinct old endpoints with one common volume. For U the two ordered pairs may be identical, share one endpoint in at most four ways, or share none. Reversed identical pairs cannot both be causal. The two inserted interiors contribute the square of the common volume. Each distinct old endpoint contributes one intensity factor by Poisson insertion. One anchor integral is bounded by $L^4$ whenever it has not already been included in a J. This accounts for coincident endpoint terms even when the source and detector use exactly the same sites.

### A first bound using volumes alone

The following estimates have no extra directional assumptions.

$$
J_1\le A_0 A_1 k^8 L^4,\qquad
J_2\le A_0 A_2 k^{12} L^4,\qquad
J_3\le A_1 A_2 k^{16} L^8 .
$$

For the first two, bound the intersection by the volume of one interval. For the third, integrate one common point z in the first interval and bound the remaining overlap by its full volume. For the second pair constrained to contain z, the allowed translations at fixed displacement occupy at most V of that displacement. Thus its integrated weight is at most $A_1 k^6L^2$. The first pair contributes at most $L^4 A_2 k^{10} L^2$.

Substitution with $ρε=k^{-4}$, $ε\le1$, $R\ge1$ gives a coefficient of $εR^2$ no larger than

$$
|\beta|\left[2M_0\sqrt{A_0}+4M_1\sqrt{A_1(1+A_0)}
+M_2\sqrt{A_2(1+4A_0+A_1)}\right]<12000 .
$$

## 3. Sharpening by intersecting two light-cone regions

For a shared endpoint use the [angular-cap integral](../LAW-0340/four.md) with $e^{-cs}$ in place of W. In particular

$$
\int dz\left(\int_{y:z\in I_{xy}}e^{-cs(x-y)}dy\right)^2
\le H(c) k^{10}L^2,\qquad H(c)=4(6/c)^2 A_0(c).
$$

This gives $J_1\le H(1/4)k^{10}L^2$. For $J_2$, bound one factor of the common volume by $\sqrt{VV'}$ and use $\sqrt{s}e^{-s/8}\le2/\sqrt e$. Then $J_2\le (4/e)H(1/8) k^{14}L^2$.

For **four distinct endpoints** retain the directions of the displacements. At fixed d and d' let I and I' be the corresponding intervals positioned with one end at zero, and h their relative translation. Integration of $|I\cap(I'+h)|$ over h gives $VV'$ by Fubini. To bound the integral of its square, it remains to bound the maximum overlap volume. If the spatial directions are n and n' and $q=1-\mathbf n\cdot\mathbf n'$, then uniformly in h,

$$
|I\cap(I'+h)|\le
\min\left\{\sqrt{VV'},\frac{uu'\tau\tau'}{q}\right\}.
$$

Indeed each causal interval lies between two planes of constant $t-\mathbf n\cdot\mathbf x$ separated by u in that coordinate. The two coordinates transverse to n have widths at most τ, as follows by boosting along n to the interval rest frame. Use the two planes' respective null coordinates and those two transverse coordinates as four integration variables. The absolute Jacobian is q. This gives $uu'\tau^2/q$. Taking transverse coordinates for the other interval gives $uu'\tau'^2/q$, so their geometric mean suffices. Parallel directions use the volume bound.

After dropping any orientation restrictions on the two displacements, q is uniform on [0,2]. For $A=\sqrt{VV'}$ and $B=uu'\tau\tau'$ the angular average of $\min(A,B/q)$ is at most $B[1+\log^+(2A/B)]/2$, where $\log^+ x=\max(0,\log x)$. Since $2A/B=2\alpha vv'/(\tau\tau')$ and $2\alpha<1$, the logarithm is at most $2\log R+\log^+(k/\tau)+\log^+(k/\tau')$.

With $c=1/4$ the remaining integrals obey

$$
\begin{aligned}
\int W V u\tau\,d^4d&\le C k^9 L,& C&=\frac{\pi\alpha\Gamma(9/4)}{4(c\alpha)^{9/4}}<300,\\
\int W V u\tau\log^+(k/\tau)\,d^4d&\le D k^9 L,& D&=\frac{\pi\alpha}{4(c\alpha)^2}=96 .
\end{aligned}
$$

Substitute $u=\tau^2/v$, bound $(v-u)^2\le v^2$ and $\log^+(k/\tau)\le k/\tau$, then extend the τ integration. One can bound $\Gamma(9/4)$ by $2^{1/4}$ by Hölder interpolation. Including the $L^4$ translation allowance for the first anchor gives

$$
J_3\le k^{18} L^6\left[\tfrac12 C^2(1+2\log R)+CD\right] .
$$

Putting $H(1/4)<8870$ and $(4/e)H(1/8)<73800$ into the three terms now gives

$$
\frac{\operatorname{SD}(Y)}{|\beta| εR}
\le 2M_0\sqrt{A_0}
+4M_1\sqrt{ε A_1+8870}
+M_2\sqrt{ε^2 A_2+4ε\cdot73800+73800+90000\log R}.
$$

Here $73800$ in the final two terms comes both from the shared-endpoint estimate and from $300^2/2+300\cdot96$. This proves the stated bounds by using $ε\le1$ and then, for the last numeric bound, $\log R\le19\log 10$. No independence approximation between causal intervals or across readouts on the same sprinkling enters.

## What this establishes

This controls all higher Poisson fluctuations collectively. Determining the full response requires the mean and the complete first projection. A large pointwise fluctuation and a small integrated remainder are compatible. An actual readout may use order-dependent profiles, binary outcomes, a propagator inverse or a different geometry distribution. The proof does not cover those changes. Profiles, density, length and coordinates are supplied externally. There is no inference of a physical clock or ruler, an observed scattering rate, or an empirical exclusion. The bounds are analytical, independent of any simulated realization.
