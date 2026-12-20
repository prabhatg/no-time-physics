# Which hidden degrees of freedom can erase the response?

In the [junction](junction.md), local auxiliary variables can erase the classical signal. Temperature adds a constraint because one apparatus must reproduce a function. The following classification uses ordinary harmonic oscillators, unique factorization, a finite recurrence and Jensen's formula. The proposed application concerns the information in the signed spectra. No priority claim is made.

## Where the first quantum correction occurs

Assume unit inertia and ℏ, all charge sectors, positive K, fixed transport, and a common inverse temperature β. Each eigenvalue of the complex stiffness gives two real modes of frequency $w=\sqrt\lambda$. Their joint partition function is $[2\sinh(\beta w/2)]^{-2}$. Write D for the third difference over the eight geometries with positive signs on odd settings. At fixed L set $k=6L+3$. Then

$$
D\,\mathrm{tr}(K^p)=0\quad (0\le p<k),\qquad D\,\mathrm{tr}(K^k)=4k.
$$

**Walk proof.** Write the stiffness as its all-chain value plus the sum of three bit times edit matrices. Expand the trace into cyclic words. D removes every word missing any edit. For L positive, a walk between any two distinct edit supports needs at least 2L unedited edges via a common endpoint. In a cyclic sequence containing all three edits there are at least three changes of arm and three edit steps. Equality requires three shortest connections, one per change, and no spare step. An edit has no matrix entry joining its two ports. Thus the walk stays near one common end and uses each port's +1 diagonal edit once. Every connecting path retraces when multiplied around the cycle, canceling its phases. There are two ends, two cyclic orders and k choices of origin for a distinguished edit. For L zero, the three steps must all be edits. Only the two common diagonal entries can connect all three, giving 12. Arbitrarily large masses or pinning affect later coefficients. This argument requires the two routes within each diamond to carry identical total transport, in a gauge with the transport on the last bond of the arm.

The product for sinh gives, for $|\beta|\max w<2\pi$,

$$
\log R_{q}-\log R_{cl}
=2\sum_{p\ge1}\frac{(-1)^p}{p}\zeta(2p)(\beta/2\pi)^{2p}D\,\mathrm{tr}(K^p)
=-8\zeta(2k)(\beta/2\pi)^{2k}+O(\beta^{2k+2}).
$$

The constant term is the classical determinant because the total number of modes is unchanged. This predicts a temperature power **12L+6** independent of the two twists. It reads graph separation under a known dynamics. It needs calibrated inertia, spring energy and temperature to be used as a ruler.

[Integer Newton sums](junction.log) at L=0,1,2,4,8 give 12,36,60,108,204 at onset and zeros before, in both backgrounds. At β=.25, the [high precision ratios](waves.log) to the leading correction range from .938 to .973 through L=2. At L=0 the first vacuum energy contrasts are .0228162 and −.00146185. At β=4 the classical 1% forecast fails for both, with log ratios −.112342 and .014313. At β=1 all six tests pass. These finite-temperature calculations use numerical diagonalization. Only the moments are exact.

## Finite auxiliary spectra, necessary and sufficient condition

Let $d_w$ be the net number of **real** oscillators at w, counted with signs in D. Permit each geometry its own independent auxiliary partition factor $A_j(\beta)=\sum_l a_{jl}e^{-\beta E_{jl}}$ with finitely many fixed real energies and positive weights. Even nonlocal choices are allowed. Denote products on the two sides by $A_+,A_-$. Exact cancellation on any open positive interval requires

$$
A_+/A_-=\prod_w [2\sinh(\beta w/2)]^{d_w}.
$$

**Claim.** Such factors exist if and only if each equivalence class under rational frequency ratios has zero sum of d. Inverting the desired response just interchanges the sides.

* Sufficiency. In each finite class choose Ω so all frequencies are integer multiples $m\Omega$. Cancel the common sinh factors. Each remaining $\sinh(mx)/\sinh(x)$ is a sum of m exponentials with unit coefficients and exponents $m-1,m-3,\ldots,1-m$ times x. Products are still finite positive sums. Put the two products in any cells of the respective signs. A common energy shift can make both products use nonnegative energies.
* Necessity. Cross-multiply and extend the entire identity. At every $\beta=2\pi i j/\Omega$, j a positive integer, each mode of this class contributes one simple zero, every other class none. A nonzero net count forces one auxiliary product to vanish at every such j. This gives a finite sum $F(j)=\sum a_l x_l^j$ with all $x_l\ne0$, $F(0)>0$, and $F(j)=0$ for all positive j. Eliminate the first term by taking $F(j+1)-x_1 F(j)$ and induct. Its value at zero must vanish, hence $F(0)=0$, a contradiction. [Lean](Junction.lean) verifies the finite recurrence obstruction for arbitrary lists and the sine ladder identity. Analytic continuation and the application to multiplicities are on paper.

[Exact factorization](spectrum.py) takes the integer characteristic polynomial of the doubled cyclotomic representation and halves all exponents. If two positive roots of monic irreducible polynomials are related by a rational square q, all conjugates scale by q. Thus the degrees agree, q equals the ratio of root sums and the coefficients at depth i scale by $q^i$. Conversely these tests pair all roots by scaling. Within a single irreducible factor a positive scaling permuting its finite positive roots is necessarily 1. Hence the signed multiplicity per paired root suffices. The [full factors](spectrum.log) certify imbalance for flat, twist and their quotient at each L=0,1,2,4 with s=1 and zero mass. Frequencies 1 and 2 with opposite signs pass the commensurate control.

## What is the least continuous auxiliary energy range?

This extension is exploratory. Allow positive finite measures of energies bounded below in place of the sums. The Laplace identity holds in the right half plane. Approaching the same imaginary points from the right still forces zeros by continuity of both bounded transforms there and the excess order of the sinh zeros. The pushforward of the required auxiliary product measure modulo Ω has all nonconstant Fourier coefficients zero. Trigonometric polynomial density makes it uniform. It has no atom, so no finite-total-weight countable spectrum can do this. The spectrum of a full oscillator evades the finite-weight premise.

A sharper result applies after canceling identical modes when each remaining class contains only one distinct frequency. Suppose the auxiliary products have compact support. Then their energy spans obey

$$
W_+\ge\sum_{d_w>0}d_w w,\qquad W_-\ge\sum_{d_w<0}|d_w| w.
$$

Center one support of width W and divide its transform by its positive value at zero. The circle mean of log modulus at radius r is at most $Wr/\pi$, by bounding its integrand by $Wr|\cos\theta|/2$. Jensen's formula equates the mean to the integral of the zero count divided by radius. The required distinct imaginary ladders alone contribute at least $2\sum |d_w|\lfloor tw/(2\pi)\rfloor$ zeros up to radius t on that side. Integrate from 1 to r, divide by r and take the limit. This proves the bound. It is sharp here because the total signed count is zero. For each excess real mode convolve one Lebesgue interval $[-w/2,w/2]$ on its assigned side. Each transform is $2\sinh(\beta w/2)/\beta$, and the powers of β cancel. This construction tunes a whole hidden spectrum to geometry. It has no demonstrated causal implementation.

For L=0 flat the single-frequency hypothesis holds. Isolating each real polynomial root with rational endpoints and enclosing square roots gives minimum aggregate spans **63.40056466911402** on the negative side and **63.44619709524383** on the positive side in the chosen units ([arithmetic](resources.py), [enclosures](resources.log)). The bound applies to the product across four cells per sign. It does not bound every individual cell.

## Finite records are much weaker

The signed second difference $C=\log R(1)-2\log R(2)+\log R(3)$ removes even arbitrary static switch energies and degeneracies, including the [forest labels](review_math.md). It equals the integral of D of energy variance over [1,3] with triangular weight peaking at 2. [Two calculations](thermal.log) agree within the registered tolerance. The answers are −.00545695 and −.00310983. With unmodified probabilities, independent readings and equal N per temperature, the asymptotic variance is $\sum_{t,j}c_t^2/p_{tj}$ divided by N for coefficients (1,−2,1). Nominal three-standard-deviation resolution needs **346 million** or **1.64 billion** preparations per temperature. This omits failed preparations, losses and calibration drift.

The interval construction has a two-node positive Gaussian quadrature in $X=\exp(-E)$ for each cell. It exactly matches moments of degree 0 through 3. Therefore two weighted hidden levels per cell can erase all three readings. [Explicit levels](thermal.py) yield residuals below 1e−10 there, yet −.000517 and −.0000608 at β=1.5. A hidden full oscillator network with one switch complemented cancels the response identically by parity. Truncating each hidden mode to 64 levels leaves maximum residuals of 2.87e−9 and 1.43e−14 on the 81-point grid. No finite-precision rejection of unrestricted hidden levels follows. A useful new experiment would cap both energy span and auxiliary dimension independently, then test a withheld temperature. A charge-conserving preparation needs a fresh calculation.
