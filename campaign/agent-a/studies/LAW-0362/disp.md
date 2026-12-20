# How tightly can six Euclidean readings constrain shear?

[Design](dispplan.md) · [Standalone evaluator](disp.py) · [Bounds and rivals](disp.log)

**Independent mathematical audit.** I received the positive shear-cut hypothesis and the desired contact test, without the primary evaluator or its numerical scores. This test uses a scalar benchmark in its own common normalization. A static value and five positive Euclidean momenta constrain a seventh reading, yet two continuous spectra agreeing at all six readings, around threshold and at high energies can differ by **8.99% of the reference** at that seventh point. No full particle theory is asserted for the rival spectra.

The method belongs to established multipoint Stieltjes interpolation. [Aubin, Blum, Golterman and Peris, Sec. II](https://arxiv.org/pdf/1205.3695) review the optimal bounds and their application to hadronic vacuum polarization. Here the reduction uses three subtractions for the stress cut. The numerical design, constructive rivals and measurement error budget are applications of this mathematics. No priority claim is made.

## Scope of the contact cancellation

Let x be squared Euclidean momentum in mass units. Normalize a single transverse traceless polarization so the kernel is $1/(s+x)$ with a nonnegative spectral measure $dW$ on $s\ge4$. Allow growth of the density like $s^2$. The bare integral is divergent. Impose a common upper limit, add real polynomial contacts of degree at most two in x and remove that limit after subtraction. Write $a=1/4$, $b=1$ and define the observed quantity
$$
 D(t)=-[0,a,b,t]\Pi=\int\frac{dW(s)}{s(s+a)(s+b)(s+t)}.
$$
This follows by interpolating the kernel at the first three points. The residual after the minus sign is positive and integrable. Equivalently, if $P_2$ interpolates the three anchors, $\Pi(x)=P_2(x)-x(x-a)(x-b)D(x)$. The static slope is $P'_2(0)-abD(0)$. The anchors set $P_2$ and can be chosen independently of a spectrum when the three subtractions are free. The examples choose $P_2=x$.

The Einstein coefficient itself can be shifted by an independent linear counterterm with no change in any D. Raw readings constrain that freedom, but still allow the slope variation quantified below. If degree-three contacts are permitted, a term $c x^3$ shifts D by $-c$. A local polynomial proportional to $x(x-a)(x-b)(x-4)(x-16)(x-64)$ preserves all six raw readings and shifts the seventh arbitrarily. This term starts at linear order. If that order is fixed separately one extra factor of x still shifts the seventh reading. These are source contacts, with no extra propagating field in this argument. A scalar improvement proportional to $q_\mu q_\nu-\eta_{\mu\nu}q^2$ vanishes in a traceless transverse contraction, whereas a coupling of Ricci curvature to a tensor with nonzero shear can change the cut. In linearized transverse traceless gauge $R_{\mu\nu}^{(1)}=-\Box h_{\mu\nu}/2$, so a nonzero shear form factor is multiplied by a momentum factor. The bounds apply to the resulting physical positive measure only if the high-energy and subtraction hypotheses still hold.

## Sharp interpolation with three differences

Let $t_i=4,16,64$, $P(s)=\prod_i(s+t_i)$, $d\nu=dW/[s(s+a)(s+b)P(s)]$. Its first three moments $M_j$ exist and follow from exact calibration by quadratic interpolation.
$$
 M_j=\sum_i \frac{(-t_i)^j D(t_i)}{\prod_{k\ne i}(t_k-t_i)},\qquad j=0,1,2.
$$
For $M_0>0$ put $m=M_1/M_0$, $v=M_2/M_0-m^2$. Assume $m>4,v>0$ as verified here. A zero variance instead forces a point mass. Divide $P(s)$ by $s+t$ to get a quadratic Q and remainder $P(-t)$. Then
$$
 D(t)=\int Q\,d\nu+P(-t)\int h_t\,d\nu,\qquad h_t(s)=1/(s+t).
$$
The quadratic part is known. A lower line L tangent at m and upper quadratic U interpolating at 4 and tangent at $j=m+v/(m-4)$ satisfy
$$
 h_t(s)-L(s)=\frac{(s-m)^2}{(m+t)^2(s+t)},\qquad
 U(s)-h_t(s)=\frac{(s-4)(s-j)^2}{(t+4)(t+j)^2(s+t)}.
$$
Their integrated bounds on the last integral are $M_0/(m+t)$ and $M_0[p/(4+t)+(1-p)/(j+t)]$, with $p=v/(v+(m-4)^2)$. Multiply in reversed order when $P(-t)<0$. The upper bound on the integral is attained by mass fractions p and 1−p at 4 and j. For the lower bound, put two atoms at $m-d,m+v/d$ with fractions $v/(v+d^2),d^2/(v+d^2)$. These have exactly the right first two normalized moments. Let d decrease to zero. This endpoint is an infimum. Keeping the ultraviolet coefficient fixed at one and the gap at four does not change the limiting bounds. Add an arbitrarily small fraction of the reference density everywhere and the remainder of its tail above a growing cutoff, then repeat the construction on the residual moments. Those moments converge to the original interior point.

With only 4 and 16 for calibration, normalize the integrand for D(4) as a probability. The mean of $u=(s+4)/(s+16)$ is D(16)/D(4). The target ratio is the mean of $12u/[t-4+(16-t)u]$ on $[.4,1]$. Its curvature has one sign at each requested target, so the tangent at the mean and the endpoint chord suffice.

## Numbers and tolerances

The synthetic density is $s^2(1-4/s)^{5/2}$, the shape for a free massive scalar shear channel. At 4,16,64 the calibrated D values are .05615779610, .04077437502, .02270188815. The deterministic Arb calculation changes variables to $r=\sqrt{1-4/s}$ to integrate a smooth rational integrand. A second real quadrature uses $4/s$ directly. The table rounds intervals outwards.

|Held argument|Reference|Two differences|Three differences|Three with ±.01% errors|
|---|---:|---:|---:|---:|
|256|.0100014973|.00629366–.03130766|.00850390–.01305718|.00850029–.01307067|
|0|.0668929078|.06423617–.08179684|.06520186–.07296910|.06518407–.07300651|

The errors are simultaneous deterministic bounds on the three D values. Correlated anchor noise in raw readings would need separate propagation. To certify each error extreme, integrate the corresponding optimal polynomial $Q+P(-t)L$ or $Q+P(-t)U$. This is a linear combination of input differences, with coefficient i given by the polynomial at $-t_i$ divided by $\prod_{k\ne i}(t_k-t_i)$. Move to the calibration box corner selected by these coefficient signs. Recompute the certificate there. The signs stay unchanged and the corner moments remain feasible. Thus this one fixed polynomial bounds the entire box and is sharp in its closure. The script also checks all eight corners. The larger uncertainty in these examples is the unknown spectrum.

## Constructive counterexamples

Two examples retain one percent of the reference continuum everywhere and its full tail above one million in s. Solving for the residual two masses as above, using the low point 4.001 or the high point 100,000, gives D(256) .00851938 and .01301348, differing by 44.93% of the reference. The two static slopes are .98177355 and .98369510. The [log](disp.log) gives the atom positions and W weights. The extreme upper atom has an exceptionally large residue. A known upper bound on finite-window strength could exclude that rival.

**Exploratory response to that objection.** Four disjoint continuous bumps lie between the edges 5,12,32,128,4096. On each interval let $u$ rescale $4/s$ to [0,1], and $B_j=4u(1-u)$ there and zero outside. Form the three-by-four array from the calibration integrals of each reference-weighted bump. Its alternating signed minors give a null vector c by cofactor expansion. Scale its largest absolute component to .99. Multiply the reference density by $1\pm\sum c_jB_j$. Both spectra are continuous and nonnegative, and exactly agree below 5 and above 4096. They have identical calibration by construction. D(256) becomes .01045093 or .00955207. Constructing fully local covariant matter theories for these spectra would be a stronger demand. This audit constrains identifiability from the stated spectral premises alone.

The Euclidean scales and analytic continuation are supplied. No duration or length is derived, and a fundamental metric with the same records remains viable.
