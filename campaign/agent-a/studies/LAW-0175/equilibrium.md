# Which count can be held fixed?

**VERIFIED in linear geometry.** The [Jacobson premise](https://arxiv.org/abs/1505.04753) holds the proper three-volume of a ball fixed. With half-duration R, waist area A, spatial volume $V_3$ and full diamond volume $V_4$, the two shape derivatives are
$$
\delta A_3=\delta A-2\delta V_3/R,\qquad
\delta A_4=\delta A-3\delta V_4/R^2.
$$
Both remove a common dilation. They differ under a general perturbation. Let $K=4\pi R^4/15$ and n be the unit time normal. At leading small curvature with no gradients,
$$
-\delta A_3/K=\delta G_{nn},\qquad
-\delta A_4/K=\delta G_{nn}+\mathcal R/6.
$$
The [two-scalar proof](trace/README.md) extends this to all wavelengths at first order, with different filters F and C on the Einstein and Ricci terms. These formulas use smooth means. Conditioning on a finite observed N alone does not impose a deterministic volume.

**CONDITIONAL gravity.** Suppose the area entropy coefficient is η and the change in matter entropy is the conformal vacuum modular energy $2\pi\int_B (R^2-r^2)\delta T_{nn}/(2R)\,d^3x$. With fixed spatial volume, stationarity recovers $M^2\delta G=\delta T$ for nonconstant modes with $M^2=\eta/(2\pi)$ under the assumptions in [the two-radius theorem](modular/README.md). At fixed four-volume the **differences** of leading local equations in different frames still imply the trace-free equation. The residual tensor has equal quadratic form on all unit timelike normals and hence is a metric multiple. Conservation and Bianchi make that multiple constant. A common vacuum reference may then leave Λ free. This argument deliberately drops the common absolute equation.

**REFUTED in scope.** Requiring the absolute fixed-four-volume equation in every frame with the unchanged matter rule gives an extra constraint. For inhomogeneous conserved modes, the [all-boost argument](trace/README.md) forces zero scalar curvature. This is compatible with conformal matter at first order and incompatible with generic massive matter inserted under that same rule. Massive modular Hamiltonians can differ. A cosmological constant cannot cancel a spatially varying trace. This is a test of the proposed substitution, not an exclusion of entanglement gravity in general.

## An order implementation and a proposed correction

**CONDITIONAL experiment.** Set spacing one. In a unit coordinate diamond $r+|t|<1$ use
$$
g=R^2\sqrt{(1+2u t^2+2v r^2)/(1+B)}\,\eta_{\rm flat},\qquad
B=2u/15+4v/5,\qquad R=(3N/(2\pi))^{1/4}.
$$
Thus $\langle t^2\rangle=1/15$, $\langle r^2\rangle=2/5$ in flat coordinates. Coordinate null cones are unchanged. At the center to first order, $R^2G_{00}=-6v$ in an orthonormal frame and $R^2\mathcal R=6(u-3v)$. The exact waist area ratio is $\sqrt{(1+2v)/(1+B)}$. Its first variation is $-u/15+3v/5$. The spatial volume fraction changes by $-u/10+3v/10$. Subtracting two thirds of the latter gives $2v/5$, the Einstein prediction.

**VERIFIED count inversion.** Supply tips, the waist cut and marked subintervals of half the coordinate radius centered at times 0 and −1/2 on axis. For their counts define f,g respectively as 16 times the fraction minus one. Integrating the quadratic density gives $10E f=-(u+6v)/(1+B)$ and $10E g=(4u-6v)/(1+B)$. Hence $U=2(g-f), V=(-10f-U)/6$ estimate $u/(1+B),v/(1+B)$ without coordinates in the decoder. The comparison $P=2V/5$ is first-order curvature with a known finite-amplitude denominator. This measures curvature under the stated shape model. Selecting those subintervals on an unmarked order is open. The simulation does not condition all translated subdiamonds independently.

**CONDITIONAL edge and volume.** Draw exactly N independent proper-volume points inside and a Poisson exterior covering full future cones. Following [Barton et al.](https://arxiv.org/abs/1909.08620) and [LAW-0172](../LAW-0172/horizon.md), count exterior bases with precisely one successor anywhere before the cut, that successor inside. Call this L. Count also J, maximal points of the lower internal half. Only bases within 2.4 flat spacings of the cut are used. This is a supplied numerical depth window. The leading flat infinite-depth normalizations are
$$
a=\sqrt3/10,\qquad m=\int_0^\infty e^{-\pi t^4/3}dt=(3/\pi)^{1/4}\Gamma(1/4)/4.
$$
The latter follows since a point at depth t is maximal iff its future cone is empty. The proposed observable is the variation of
$$
A_*={L\over a\,4\pi R^2},\qquad H_*=A_*-{2\over3}{J\over m\,4\pi R^3/3}.
$$
This is a spatial-volume Lagrange multiplier in a fixed-N sample. It does not derive the constraint from shared records. The subtraction was proposed after the initial link rows and before counting maxima. It preserves the original angular draws and uses fresh angles for the previously unobserved interior. The window tail is exponentially small in depth to the fourth power in flat space. To define an exact continuum limit, take the depth large in microscopic units and small relative to R.

**VERIFIED numerical comparison.** All 640 records retained, 64 per row, including exterior counts. The fast grid and direct tree algorithms agree on every L. The positive and negative secants have steps .36 in u and .18 in v. Parentheses below give one Monte Carlo standard error on each paired residual, retaining within-record correlations. The scalar-flat row combines three times the u slope plus the v slope. It is a directional derivative only in the small-step limit.

| N | slope | raw − P | corrected − P |
|---:|---|---:|---:|
|32768|u|−.0243 (.0143)|+.0370 (.0144)|
|32768|v|+.0853 (.0274)|−.0683 (.0277)|
|262144|u|−.0810 (.0105)|−.0188 (.0105)|
|262144|v|+.1064 (.0190)|−.0693 (.0192)|
|262144|scalar-flat|−.1366 (.0348)|−.1257 (.0343)|

**REFUTED exact finite identification.** At the larger size the correction reduces the individual discrepancies but fails equality. It worsens u at the smaller size. Flat L is only 90.02% and 93.66% of the planar expectation. No offset has been fitted. [Samples](counts.dat) give N,u,v,L,U,V in row order. [Maxima](maxima.dat) use the same row order. [Statistics](balance.log) · [sampling](sprinkle.py) · [grid](edge.cpp).

## Why the finite counts miss

**VERIFIED analytical reduction.** In flat-spacing coordinates put a base at depth t, radial distance $d=R+x$, $-t<x<t$. Its allowed successor at depth s lies in the intersection of balls with radii $R-s,t-s$ separated by d. At flat density the allowed volume b satisfies
$$
db={\pi(t-x)^3\over48}[5Rt+3Rx-2t^2+tx+x^2],\qquad
\int_{-t}^t d^2 b\,dx={2\pi t^5\over315}(42R^2-49Rt+17t^2).
$$
Here db is a product. This gives an order $1/R$ loss even before a perturbation. At nonconstant density integrate the radial cap at radius y with measure $\pi y[(t-s)^2-(y-d)^2]dy/d$ from $d-t+s$ to $R-s$, $0<s<(t-x)/2$. Weight by the same quadratic density and let h be the weighted full cone. The exact success probability is $b(1-b/N)^{N-1}e^{b-h}$ by one binomial hit and no outside hits. For an interior point the entire future before the cut is inside. Its maximal probability is $(1-h/N)^{N-1}$. Integrate against the base intensity. No assumption of independent successful links is needed.

**VERIFIED numerical diagnostic.** The [flat integral](lens.log) predicts 244.11 and 722.04 edges versus 245.08 and 721.25 measured. The [curved integral](limit.log) reproduces all 20 means within 2.17 sample standard errors, with outer quadrature 48 vs 80 changing absolute counts by less than 1e−7 at the tested sizes. Inner six-node integrations are polynomial. This is a consistency check after scoring. At R=18.8092 the predicted finite v secant of the corrected statistic is .35982. The small-step slope there is .34587, at R=100 it is .39016 and at R=10000 it is .39990. At the last radius the uncorrected u slope is −.066663 and the corrected one −.0000024. Finite step and finite density both matter. The extrapolation is a quadrature, not an enormous sprinkling.

![Raw and corrected count response](response.svg)

## Is this a quantum entropy law?

**REFUTED for the existing whole-wire vacuum.** [LAW-0174](../LAW-0174/cut/README.md) supplies passive oscillator ports. The vacuum is a product across complete wires and stays so. Coherent displacements can carry energy without changing that entropy. Heating a pure mode to a one-quantum mixture of probability p gives $-p\ln p+O(p)$, with no finite derivative at zero. The port first law required above is therefore missing on this partition. Endpoint subalgebras and genuine vacuum entanglement are separate possibilities.

**CONDITIONAL positive control.** In [ports.py](ports.py) assign N independent mixed binary ports with occupation 1/3 and first derivative $\ln 2$. With an imposed central Einstein stress derivative $-6M^2/R^2$ per v choose $p'=2\pi K(-6M^2/R^2)/(N\ln 2)$. This encodes the modular identity explicitly and tests the remaining normalization. The [finite difference](ports.log) at N=262144 with one nat per molecule gives a corrected residual +.14493 per v for the single heat-filter unit, −10.05493 for W=54. With matching area entropy and the nested-count stress, the residual is −.06935. The populated ports are an instrument control. A single local stress operator serving every boosted diamond, its energy supply, and its vacuum remain unconstructed.
