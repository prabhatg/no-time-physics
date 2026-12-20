# Can a finite spectral measurement bound the vacuum difference?

[Free-particle audit](cut.md) · [Interval evaluator](bands.py) · [85 spectra at three endpoints](bands.csv) · [Widths](bands.log) · [Instrument controls](channels.log) · [Prior cycle](../LAW-0353/ring.md)

## One action, two response channels

Take two complex scalar bands with squared masses $B_\pi$ and its isospectral partner, and a Dirac band with squared masses $B_0$. Here $B_\theta=A_\theta^\dagger A_\theta$, $A_\theta=\mathrm{diag}(\sqrt{k_i})D_\theta\mathrm{diag}(1/\sqrt{w_i})$ and $D_\theta$ is a cyclic forward difference with seam phase θ. The ring is internal, with n≥3 and positive site and link weights. Use the canonical local free kinetic actions in four dimensions, with improvement $\xi R|\phi|^2$ on scalars, the symmetric Dirac stress and a unit vector charge (conjugate fields as needed). Couple the action to a metric and an external gauge source. Differentiating gives conserved stress and current operators. Their connected auto-spectra are separately positive. A derivative of a time-ordered product can contain contact terms. Here the inputs are the timelike Wightman cuts, with source calibrations removed.

Write $s=q^2>0$ in signature +−−−, and use the [projector convention](cut.md)
$$
a=48\pi A/s^2,\quad b=48\pi B/s^2,\quad j=4\pi J/s.
$$
A and B are spin-two and spin-zero stress weights. J is the transverse current weight. The on-shell square of each mass is x. Let $\beta=(1-4x/s)^{1/2}$ above threshold and zero below. At conformal improvement the contributions per eigenvalue are

|Band|a|b|j|
|---|---|---|---|
|Two complex scalars|$2\beta^5/5$|$\beta(1-\beta^2)^2$|$\beta^3/3$|
|Dirac|$\beta^3-2\beta^5/5$|$\beta^3(1-\beta^2)$|$\beta-\beta^3/3$|

Fermions enter these probabilities with a positive sign. The comparison changes sign because the spin and current weights differ. Define $\Delta g$ as a sum over scalar-band eigenvalues minus a sum over Dirac eigenvalues. The equal-mass null and two splitting tests are
$$
15(a+b-j)=\Delta f(4x/s),\qquad
15(a+2s a'/3-j)=\Delta h(4x/s),
$$
$$
f(z)=\sqrt{1-z}(1-7z+21z^2),\qquad
h(z)=(1-z)^{3/2}(1+4z).
$$
Extend both by zero above z=1. For the second relation use $2\beta s\beta'=1-\beta^2$. The zero threshold value of a prevents an endpoint delta. In an equal pair $a=\beta^3$ and $a+2sa'/3=\beta=j$. Neither a nor j contains the scalar trace improvement. The second test therefore survives an unknown ξ within this free action. Each kernel is positive strictly inside the threshold. For a finite inventory the first unmatched mass can be isolated on an open band. Null spectra throughout require exact multiplicity balance even when the individual masses are unknown.

## A reconstruction that uses no derivative data

Let $\rho$ denote the signed one-loop energy of the twist relative to equal twists with common local terms. On this ring $\Delta 1=\Delta x=\Delta x^2=0$. Equivalently a closed walk must wind before distinguishing the phases. In the [earlier determinant normalization](../LAW-0353/ring.md), integrating the log determinant over Euclidean momentum gives $\rho=\Delta(x^2\log(x/\mu^2))/(16\pi^2)$, with zero at x=0 and no μ dependence. Define two partial readings at upper squared energy S,

$$
F(S)=-\frac{1}{416\pi^2}\int_0^S s(a+b-j)\,ds,\qquad
H(S)=\frac{(2/3)S^2a(S)-\int_0^S s(a/3+j)\,ds}{96\pi^2}.
$$

Integration by parts replaces a derivative with one endpoint reading. For any of these kernels $g=g_0+g_1z+g_2z^2+\cdots$, integrate $s\,g(4x/s)$ from threshold to S. With $u=s/(4x)$ the large upper limit gives powers $S^2$, $xS$, $x^2\log S$, a universal constant times $x^2$ and $-16g_2 x^2\log x$. The three moment identities remove all but the last term. The second coefficients of f and h are $195/8$ and $-45/8$. Therefore

$$
\boxed{F(\infty)=H(\infty)=\rho.}
$$

This is an inverse problem with known particle content. An independent cosmological counterterm can change the total energy without changing any of these cuts. The response is still measurable in principle in the fixed-volume branch, where its absolute gravitational interpretation is lost. No identification of a hidden ring in observed matter is assumed.

## A two-sided bound before the ultraviolet tail is measured

This extension was derived after the initial freeze. Let $S>U=4\max x$ and $\epsilon=(-1)^{n+1}$. All $M_k=\Delta x^k$ for $k\ge n$ have sign ε by odd winding. The coefficient $b_k$ of $\sqrt{1-z}$ obeys $2k b_k=(2k-3)b_{k-1}$. For $k\ge3$ the coefficients $c_k$ of f and $d_k$ of h are respectively
$$
\frac{15 b_{k-2}}{4k(k-1)}(4k^2-2k+1),\qquad
-\frac{15 b_{k-2}}{4k(k-1)}(2k-1).
$$
Thus $c_k<0<d_k$. Each omitted H term is $S^2 d_k M_k(4/S)^k/[1440\pi^2(k-2)]$. Each omitted F term divided by the corresponding H term equals
$$
r_k=-3c_k/(13d_k)=\frac3{13}\left(2k+\frac1{2k-1}\right).
$$
It increases strictly from $r_3=93/65>1$. No cancellations can undo this comparison. Hence ρ lies between
$$
\boxed{H(S)\quad\text{and}\quad H(S)+\frac{H(S)-F(S)}{r_n-1}.}
$$
H is the lower endpoint for odd n and the upper for even n. If ξ is unknown the same sign argument applied at two resolutions gives a second interval between $H(S)$ and $H(S)+[H(S)-H(S/q)]/(q^{n-2}-1)$ for $q>1,\ S/q>U$. These bounds require the complete charged spectrum up to the last threshold, the ring topology and a free-field continuation above it. A new heavy state or an interaction may invalidate both. The same argument for a general spectrum requires explicit signed moment control.

## Checks, costs and adverse cases

* The [frozen trials](protocol.md) give 85 spectra, including five uniform rings. Inverse stiffness and kinetic weights are normalized to unit mean. U in the file is rounded upward by at most about $10^{-6}$ in the chosen units. Every threshold check is repeated on the unrounded interval eigenvalues. The periodic zero follows analytically. Uniform eigenvalues are trigonometric, disordered eigenvalues use enclosed complex eigenvalues of real symmetric matrices. Arb uses 384 bits. With $v=\operatorname{acosh}\sqrt{S/(4x)}$ the primitive of $s\sqrt{1-4x/s}$ divided by $(4x)^2$ is $\sinh(4v)/16-v/4$. The next two integrals use $\sinh(2v)/2-v$ and $2(v-\tanh v)$. The massless case is explicit.
* Both partial intervals include the signed-log value where defined, including **255/255** F,H comparisons and **170/170** H-only comparisons. The analytical tail through degree 150 agrees with each full sum. Bounding remaining coefficients by 30 gives the omitted contribution below $10^{-30}$ relative on these inputs. Independent transfer quadrature passes $10^{-6}$ relative. Decimal output is rounded. Extremely narrow intervals can display equal endpoints. These are mathematical truncation intervals, not experimental confidence intervals.
* At $S/U=2,8,32$, the worst widths divided by ρ over the 85 spectra are .22245, .046109, .011106. At 32 the interval is narrower than one percent for 77/85. Three sites are hardest. The uniform case gives $\rho=.0152342009$ and at 32 the interval [.01506838,.01523516], in fourth powers of the reference hopping mass.
* [Independent source integration](channels.py) tests H from an endpoint and integrals of a and j. Changing ξ from 1/6 to zero leaves H fixed but moves F from .014997 to about −388 at the largest endpoint. At that endpoint a fractional **power** gain error on j of $3.73\times10^{-7}$ spends an entire 1% energy budget with all other errors set to zero. More bandwidth is not automatically better. With errors δF and δH the second endpoint has error at most $(r_n|\delta H|+|\delta F|)/(r_n-1)$. Finite bin response and acceptance would need calibration. The low-energy ratio 9/10 against 1 is a more accessible conditional null if there is a portal.
