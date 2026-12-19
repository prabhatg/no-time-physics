# Does a bulk projector completion predict the scalar matrix?

[Protocol](rival-plan.md) · [Prior responses](rival-input.dat) · [Conditional matrix and source predictions](rival.dat) · [Sign and contact challenges](rival.log)

This independent predictor uses only the previous shear and conformal calibration, with no additional fitted coefficients. It was frozen before checking the direct scalar Hessian. The input generator uses the same parent integration routines. Thus this is an independent **completion** of the scalar matrix, not an independent measurement of the original pair coefficients.

## What the reconstruction assumes

Suppose the static mode samples a translation-invariant, Lorentz-invariant bulk Hessian on a stationary background, with the linearized metric Ward identity and no preferred vector. With a spatial wave vector along z, conserved sources have no z components. Gauge projection removes the longitudinal metric entry. The three transverse mixed components of the scalar deformation are then proportional to (a,c,c), where a is log lapse and c is log transverse scale. Their trace is a+2c. Their traceless squared norm is 2(a−c)²/3, versus 2 for the unit shear (0,1,−1).

A and B are respectively the parent shear and conformal responses divided by their own Einstein coefficients. The only two bulk projectors give the following quadratic form in units q²/2.

$$
(a,c)M(a,c)^T=\frac{B(a+2c)^2-A(a-c)^2}{3},\qquad
M=\frac13\begin{pmatrix}B-A&2B+A\\2B+A&4B-A\end{pmatrix}.
$$

Its determinant is −AB. The Einstein point is (0,1,1) in the order (aa,ac,cc). The sum of entries is 3B by construction. Agreement on that sum alone cannot validate the mixed entry. Two independent held-out tests are $2M_{ac}-M_{cc}=A$ and $M_{cc}-M_{ac}=2M_{aa}$.

For the direct optical calculation, the independent expansion uses b=c−a and the volume exponent j=2(a+c). The pure-volume piece is $3B(j/4)^2$, adding 3B/4 to **all three** scalar entries. The first optical and volume cross term is proportional to bj=2(c²−a²). This transformation check detects an error that preserves the conformal sum.

## What a conserved source measures

For a static source write p for the **sum** of its two transverse pressures. Use a Fourier component of the conserved stress, including any supports. Take j=(energy density,−p) for the source and define the signed exchange D=−M⁻¹. Then

$$
D=\begin{pmatrix}G&-J\\-J&P\end{pmatrix},
\quad H=1/A,\quad L=1/B,
\quad G=(4H-L)/3,\quad J=(2H+L)/3,\quad P=(H-L)/3.
$$

A unit dust source gives (a,c)=(−G,J), so the slip is γ=J/G where defined. The optical coefficient is c−a=2H. A transverse null stress has p equal to its energy density and its cross response with dust gives G+J=2H. A pure transverse pressure component probes the separate small self response P. These are linear response predictions. A pressure-only Fourier mode needs a balanced realization in matter, and these dimensionless values are not an observed delay or solar-system PPN fit.

|Density|Rule|Predicted aa, ac, cc at q=8|G|H|γ|P|
|---:|---|---|---:|---:|---:|---:|
|65536|4|−.3173, .3392, −.2955|−13.884|1.0269|−1.148|−14.911|
|65536|192|−.1103, .7596, .5389|.8467|1.0201|1.4095|−.1734|
|65536|192 extra|−.0274, .9366, .8817|.9782|1.0086|1.0622|−.0304|
|262144|4|−.2080, .5670, .1510|.4279|1.0173|3.7551|−.5895|
|262144|192|−.0401, .9113, .8312|.9623|1.0087|1.0964|−.0464|
|262144|192 extra|−.0091, .9794, .9613|.9931|1.0024|1.0189|−.0094|

Only the 192-extra high-density prediction stays inside .05 of Einstein across all the matrix entries and listed source observables at every node. Its maximum matrix error is .03871. This tests proximity to Einstein within the reconstruction. The separate direct scalar calculation tests whether the reconstruction itself applies to a slab.

## Positivity and local contacts

For universal linear exchange of positive massive tensor and scalar poles plus a massless Einstein tensor, the LAW-0334 decomposition implies $H=a_0+3Y/4$ and $L=4H-3G=a_0-3Z$, with Y and Z positive sums of $x/(x+s)$, x=q² and s>0. In particular L cannot increase. Every group here increases between x=1 and 64 even allowing ±.0001 in each A and B independently. The 192-extra high-density increase is .03051. This rejects that **contact-free completion**, conditional on identifying the finite-window response with bulk exchange. It is not evidence of a physical negative-norm state.

At k+1 nodes the kth divided difference of $x/(x+s)$ for k≥1 equals $(-1)^{k+1}s/\prod_i(x_i+s)$. A polynomial contact through degree d drops out when k>d. [Exact arithmetic](rival.py) tests all subsets, maximizing the signed sum over the input uncertainty box before declaring a violation. The log records the largest remaining gap divided by the absolute weight sum and the q nodes. For d=2 and the .0001 sensitivity, the original four-layer scalar fails at both densities, while neither sign test excludes the high-density 192-extra case.

A post-score example establishes actual compatibility with the latter sensitivity. Set u=x/64 and choose

$$
H=1+.00007u+.00239u^2,\quad
L=1+.1041u-.00191u^2-3(.077625)\frac{u}{u+2.25}.
$$

One positive scalar pole of squared mass 144 and four contact coefficients reproduce all eight A=1/H and B=1/L within .000016. The parameters were selected on the same points. No new prediction is claimed. These are contacts in the **source exchange**, not the same as adding a finite polynomial to the inverse kernel. Polynomial terms may be invisible between non-overlapping sources. With unrestricted degree, eight positive x nodes cannot constrain the pole spectrum by themselves since an interpolating polynomial times x can absorb arbitrary residuals without altering a massless constant.

## A rival invisible to both original probes

A slab admits structure beyond the bulk projectors. For lapse N and spatial metric γ consider a local static term proportional to

$$\int N\sqrt{γ}\left(\Delta_γ\log N+{}^{(3)}R/4\right)^2.$$

It respects spatial coordinate changes but uses a preferred foliation. It may also be localized on the time boundaries with the corresponding surface measure. To linear order the two terms are −q²a and q²c times the wave, respectively. Both vanish together for pure transverse shear and their sum vanishes on the conformal path. Yet a coefficient 1/256 in slab units adds $x(a-c)^2/256$ to the normalized scalar quadratic form. Arithmetic substitution A→A−3x/256 in the **scalar matrix only** produces this example while the independently measured shear remains A. At q=8 in the high-density 192-extra case, G changes from .993 to 5.042. A second product with $\Delta_γ\log N$ instead of the second factor also changes the independent mixed combination. These are counterexamples to identification from the calibrations, not proposed terms in the counting rule.

A time window can mix frequencies even for an invariant bulk action. Spatial Ward identities alone cannot forbid the extra structures above. Furthermore the previously specified [one-sided surface choice](../LAW-0336/edge.md) brings the original conformal coefficient near zero at q=8, density 65536. Naively reusing the bulk inverse sends G from −13.88 to +80.58, demonstrating sensitivity to the subtraction and boundary prescription. A physical separated-source force requires a controlled stationary solution, appropriate temporal boundary conditions and an independently justified inverse. No surface fit for improved layers is assumed.

## Replay and provenance

Run python -B rival.py >rival.log with the supplied rival-input.dat (standard library only). The 48 rows are density, number of weights, extra-moment flag, q, A, B. The output rival.dat appends Maa, Mac, Mcc, determinant, G, H, γ, J, P, L. Inputs are rounded numerical coefficients. Arithmetic is exact over those decimals until output. The optional [extraction script](rival_extract.py) requires the parent study folder, one BLAS thread and parent dependencies. It checks parent file hashes, regenerates the original four-layer baseline at the parent's 512/680 resolutions and copies both 192-weight series from the previous reserve.dat. No empirical inputs are supplied.
