# How often can a correct record be available?

## Cost from the physical constraint

In the unscreened open line the key at distance x from the worker forces flux $-2B$ on x links and zero on the rest. With the supplied quadratic energy the field costs $4J\kappa x$. This is a bare one-dimensional electric cost. It does not establish the vacuum force between electrons.

On any graph with only a charge pair ±q at graph distance L, orient edges and multiply the divergence by distance from the first charge. Summing by parts and using the unit Lipschitz property gives

$$|q|L\le\sum_e |E_e|\le\sum_e E_e^2$$

for integer flux. Independently, minimizing over real flows gives $q^2 R_{\rm eff}$ on a graph of unit resistors. To see this, solve the graph Poisson equation for the source pair. The gradient flow is orthogonal to every divergence-free difference, and its quadratic cost is current times voltage drop. Take the larger bound. These are pointwise configuration bounds and hence operator bounds in a fixed charge sector. Squaring a mean flux would lose its fluctuations.

For q=2 each distance layer cut carries net two. Cuts between consecutive levels are disjoint. One crossing edge costs four, whereas two or more cost at least two by integer flux. Two independent length-L paths attain $2L$ by splitting. A real flow on M equal parallel paths costs $4L/M$. [Layer tests](paths.csv) · [Lean](Work.lean). Screening, changed boundary flux, a magnetic vacuum energy subtraction or a different energy function require new arguments.

## Two uniform bounds

Use the [reduced graph](theory.md) with $H=K+\alpha x$, $\alpha=4\kappa$, and $\|K\|\le2$ by row sums. From the localized endpoint launch $\psi$ we have $\|H\psi(\tau)\|=1$ by conservation of the second moment. The triangle inequality gives $\|\alpha x\psi\|\le3$. Hence at **every** parameter,

$$F(\tau)\le\min(1,9/(\alpha L)^2).$$

This also applies to any sector with nonnegative diagonal potential at least $\alpha L$ on P and the same norm and launch bounds. A work supply scaling with L could change the premises.

**Stronger bound for the chosen path.** Fix $R>2$, let Q project on energies at most R, and let $P_j$ project on $x\ge j$. The first $b+1$ sites 0 through b are flat. Chebyshev polynomials of the second kind satisfy $U_0=1$, $U_1(z)=2z$, $U_{n+1}=2zU_n-U_{n-1}$. The nearest-neighbor recurrence gives

$$|b+1\rangle=(-1)^{b+1}U_{b+1}(H/2)|0\rangle.$$

The identity at b uses no assumption on the potential at the next site. Since $U_n(z)$ increases for $z>1$ by its hyperbolic sine formula, $\|(1-Q)|0\rangle\|\le1/U_{b+1}(R/2)$.

On the two projected spaces set $A=P_jHP_j$, $B=QHQ$ and $X=P_jQ$. Then

$$AX-XB=-P_jH(1-P_j)Q.$$

The spectrum of A starts at least at $\alpha j-2$, and B ends at R. For positive gap $\gamma_j=\alpha j-2-R$, invert the displayed equation by integrating $e^{-tA}(AX-XB)e^{tB}$ from zero to infinity. The inverse norm is at most $1/\gamma_j$. Two disjoint boundary hops sample only layer $j-1$, with combined operator norm one. Thus $\|P_jQ\|\le\|P_{j-1}Q\|/\gamma_j$. Start at the first gap larger than one with the trivial preceding bound. Since P lies in $P_L$,

$$F(\tau)\le\left[U_{b+1}(R/2)^{-1}+\prod_{1\le j\le L,\ \alpha j>R+3}(\alpha j-2-R)^{-1}\right]^2.$$

For fixed $\alpha>0$, $R=2+\sqrt L$ gives $\exp[-\Omega(L\log L)]$ suppression as L grows. The prefix term has degree proportional to L at argument of order $\sqrt L$. At least the final half of the product has denominators proportional to L for sufficiently large L. The [implementation](field.py) uses exact rational arithmetic over a grid of R and rounds the minimum ceiling upwards. A zero R in the table identifies the elementary bound. At $L=64,\kappa=1/4$ the certified upper bound is below $1.49\times10^{-138}$ at **all** times. Floating-point tails at this size have no certified relative precision.

## Reflection protects the calculation from unresolved doublets

For $\kappa=0$ the N-site sine eigenvectors have endpoint launch weights proportional to $\sin^2(\pi j/(N+1))$. Summing the products of the squared amplitudes over modes by the finite cosine sum gives $3/[2(N+1)]$ on the two endpoints and $1/(N+1)$ on every interior vertex. All valid sites are interior, so $\bar F=h/(N+1)$. This substantial fraction depends on supplying h dwell states.

For all nominal κ, P and H commute with reflection. Fold into symmetric and antisymmetric chains of length $h=N/2$. Each contains the first h diagonal entries with a final offset −1 or +1. The folded launch has half the norm squared in each sector and validity selects sites $a+1,\ldots,h-1$. Opposite parity cross terms in the reading vanish exactly at every parameter. The two spectra can be numerically indistinguishable. Each individual tridiagonal sector has simple spectrum by the nonzero hop recurrence. The smallest computed same-parity spacing was above .000265. [Spectra](spectra.csv) retain both gap types.

Within either sector Cauchy–Schwarz bounds the squared norm of the sum of h projected amplitudes by h times the sum of their squared norms. Therefore $F(\tau)\le h\bar F$. For $L=8,\kappa=1/4$, the exact calculation gives $F(\tau)<8.361\times10^{-9}$. This rules out a hidden large peak even if a separate clock could choose the readout.

The [finite-window column](spectra.csv) integrates the full interference sum over $[0,4N]$ using $\sin(4N\Delta E)/(4N\Delta E)$ for real amplitudes. The [diagnostic states](motion.csv) include the outbound, valid and return branches separately. These are evaluator quantities. None specifies the distribution of a real sampling device.

## Independent exact calculation

For each folded sector scale H by the denominator of α to an integer matrix A. For simple spectrum the diagonal matrices in the energy basis are spanned by $I,A,\ldots,A^{h-1}$ by interpolation. Energy pinching is orthogonal projection onto that space in the trace inner product. Define

$$G_{ij}=\operatorname{tr} A^{i+j},\quad e_i=(A^i)_{00},\quad u_i=\operatorname{tr}(P A^i).$$

Then the normalized sector weight is

$$u^\mathsf{T}G^{-1}e=-\det\begin{pmatrix}G&e\\ u^\mathsf{T}&0\end{pmatrix}/\det G.$$

G is positive definite. [Exact integer implementation](exact.py) performs fraction-free determinant elimination and verifies each division. Average the two fractions. [Hexadecimal fractions](exact.log) also give the floors after multiplication by $10^{26}$.

| L=8 coupling | Dephased valid fraction |
|---:|---:|
| 0 | 48/97 |
| 1/64 | .4665797918671403 |
| 1/16 | .2823435333026346 |
| 1/4 | $1.7416905407085\times10^{-10}$ |
| 1/2, exploratory | $4.9717523166292\times10^{-17}$ |

The bound and exact projection argument are analytical. Lean and Z3 cover scalar implications and consistency checks, without formalizing spectral theory.
