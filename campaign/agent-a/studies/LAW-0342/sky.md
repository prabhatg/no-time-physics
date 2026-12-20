# Does a Y-only line produce an observable?

[Production plan](production-plan.md) · [Cosmic plan](sky-plan.md) · [Evaluator](sky.py) · [Output](sky.log) · [Prior local completion](../LAW-0341/reciprocal.md)

## One spectral channel, three uses

Take the normalized eigenmode of K at 6, with ordinary sources coupled exclusively to X. In that eigenspace $X=(1-6/6)Y=0$ and the chosen Y normalization fixes $Z_Y=6/(3+M)$, or 2, 1.5, 1 for M=0,1,3. Its rest energy is $m=\sqrt6\,\hbar c/k$. This is a conditional embedding. S turns the line into a resonance on continuation and D,Q,J have growing poles. A generic stable smeared kernel does not fix this mass or residue. The four-layer interpolation applied to this channel gives the same m with weight $Z_Y Z$ using [its residue](sharp.md), leaving X blind. This only treats the isolated channel. No positive full-spectrum completion on the order has passed.

* **Detector.** For an inertial point probe de-exciting by energy $\Omega$ in the local vacuum, integrate $2\pi\delta(\Omega-E_p)d^3p/[(2\pi)^3 2E_p]$. The line contributes $Z_Y\sqrt{\Omega^2-m^2}\,\theta(\Omega-m)/(2\pi)$ per squared detector coupling. At $2m$ this is .5513, .4135, .2757 times m. Multiply by Z for the interpolated pole alone. In a low-energy spectral approximation replace the delta mass measure by the density in sharp.md or range.md. The negative band precludes interpreting this as an unrestricted positive transition law. The X signal from this pole vanishes. A drive $X+.01Y$ gains weight $.0001Z_Y$, illustrating an extra portal assumption.
* **Heat.** For one positive real mode $f=T\int d^3p/(2\pi)^3 \log(1-e^{-E_p/T})$ and entropy density $(\rho-f)/T$ with $\rho=\int E_p n_B\,d^3p/(2\pi)^3$. At $T/m=.1,1$ the pairs $(f/m^4,s/m^3)$ are $(−1.090\,10^{-8},1.381\,10^{-6})$ and $(−.085944,.378707)$. These are counted once per canonical eigenmode regardless of port residue. For a finite local bath sum the expression over eigenvalues. For an unbounded continuous internal multiplication operator even a positive thermal function on a finite band need not be trace class. Infinitely many orthogonal packets there give a divergent trace. A detector-weighted spectral integral answers another question.
* **Vacuum.** [The prior mixing determinant](../LAW-0341/matter.md) contributes $-3\log Q_{\rm UV}/[2\pi^2(1+M)k^4]$ up to a finite piece. Altering the propagation changes the determinant and the definition of the reference vacuum. None of the four prescriptions cancels this term in the local theory or predicts a renormalized absolute vacuum energy. A finite event count or a signed spectral density supplies no such renormalization condition.

## Two collider energies

Single production through the stipulated free X source is zero. A general Standard Model cross section is undetermined. For an additional test take a local minimally coupled spectator with no portal and reduced Planck mass $M_P=2.435\,10^{18}$ GeV. Use the linearized Einstein coupling $h_{\mu\nu}T^{\mu\nu}/M_P$. With massless incoming partons the trace term vanishes at tree level. For invariant partonic s, $\beta=\sqrt{1-4m^2/s}$ above threshold, and scattering cosine c, the spin-averaged, color-stripped squared amplitudes are
$$
\frac{s^2\beta^4}{32M_P^4}
\begin{cases}
 c^2(1-c^2) & q\bar q,\\
 (1-c^2)^2 & gg .
\end{cases}
$$
For fermions contract the symmetrized current with outgoing momenta. Up to sign the numerator is $(\bar v\!\not\!k_1 u)((p_1-p_2)\cdot k_1)$ before dividing by $sM_P^2$. The spin trace gives $s^2\beta^2(1-c^2)/8$, and the second factor squared gives $s^2\beta^2 c^2/4$. For gluons the transverse stress is proportional to $s(e_1e_2+e_2e_1-\delta e_1\cdot e_2)/2$. Choose the scattering plane along one polarization. Two equal-polarization pairs give amplitudes of magnitude $s\beta^2(1-c^2)/(4M_P^2)$, the crossed pairs give zero. Integrating with identical-pair factor $\beta/(64\pi s)$ and color averages gives
$$
\hat\sigma_{q\bar q}=\frac{s\beta^5}{3\cdot7680\pi M_P^4},\qquad
\hat\sigma_{gg}=\frac{s\beta^5}{8\cdot1920\pi M_P^4}.
$$
A curvature improvement for a conformal scalar drops out against the conserved traceless source. Use positive leading-order parton densities at a common scale with momentum sum one. Since $s=x_1x_2S$ and $\beta(s)\le\beta(S)$, bounding all channels by the larger color-stripped coefficient and extending the sum to all parton pairs bounds their combined pp rate by $S\beta(S)^5/(1920\pi M_P^4)$. No PDF fit enters. This bounds these tree processes only. Exact hadronic rates require parton distributions and the underlying couplings.

|k in m|m in GeV|13.6 TeV pp ceiling in fb|100 TeV pp ceiling in fb|
|---:|---:|---:|---:|
|1e−25|4.834e9|0|0|
|1e−22|4.834e6|0|0|
|1e−19|4833.5|5.85e−59|1.80e−56|
|5e−19|966.7|3.23e−58|1.84e−56|

Pair thresholds are $k>7.108\,10^{-20}$ m and $k>9.667\,10^{-21}$ m respectively. The latter reaches shorter k kinematically. Neither offers a useful gravitational event rate in this benchmark. A Y-sensitive detector, a new portal or a different source would need an independent coupling measurement. A single line and the free X response do not determine such a coupling.

## Creation by expansion

The [old abundance test](../LAW-0341/dark.md) had one numerical match in 18 with supplied inputs. Here use a single stable, conformally coupled spectator in an external flat FLRW transition and an in-vacuum, as a conditional post-inflationary illustration. This differs from models with reheating dynamics such as [this gravitational production study](https://arxiv.org/abs/2408.11889). The frozen plan's $1.25+.75\tanh$ for **squared** scale factor has endpoints .5 and 2. The stated scale factors 1 and 2 refer to normalization by the initial scale. Rescale conformal coordinates accordingly, use $a^2=2.5+1.5\tanh(\xi/\tau)$ and quote $\tau$ in these initial physical units. Both conventions give the same scale ratio.

For $x=p_{\rm com}/m$, $D=m\tau$, write $A=\sqrt{x^2+1}$, $B=\sqrt{x^2+4}$. The rescaled oscillator obeys $\chi''+m^2(x^2+a^2)\chi=0$. With $z=(1+\tanh(\xi/\tau))/2$ factor out $z^{-iDA/2}(1-z)^{iDB/2}$. The regular in-solution is hypergeometric with parameters $h=iD(B-A)/2,1+h,1-iDA$. The negative-frequency coefficient at the far end has modulus $\sqrt{B/A}|\Gamma(1-iDA)\Gamma(iDB)/(\Gamma(h)\Gamma(1+h))|$. Therefore
$$
n_x=\frac{\sinh^2[\pi D(B-A)/2]}{\sinh(\pi DA)\sinh(\pi DB)}.
$$
Integrate with measure $m^3x^2 dx/(16\pi^2)$ and multipliers $1,mB/2,mx^2/(6B)$ for number, energy and pressure after expansion. The code compares two numerical quadratures and uses exponential forms at large x. For $x>160$, $n_x\le 2e^{-2\pi D x}$ for the tested D. At D=.1,1,10 the number densities in units of $m^3$ are .00097118, $1.0851\,10^{-6}$, $8.4664\,10^{-33}$ with $w=.2000,.0450,.00407$.

Assume conserved visible entropy and stable cold descendants, $T_{\rm rad}=10^3$ GeV, $g_*=106.75$, $s=2\pi^2g_* T_{\rm rad}^3/45$ and [baryon mass per entropy](../LAW-0341/dark.md) $8.17\,10^{-11}$ GeV. Compare $mn/(s\,8.17\,10^{-11}\ {\rm GeV})$ to [the reference ratio](https://arxiv.org/abs/1807.06209) near 5.4.

|k in m|D=.1|D=1|D=10|
|---:|---:|---:|---:|
|1e−25|1.39e35*|1.55e32*|1.21e6|
|1e−22|1.39e23*|1.55e20*|1.21e−6|
|1e−19|1.39e11|1.55e8|1.21e−18|
|5e−19|2.22e8|2.48e5|1.93e−21|

Stars indicate that the scalar energy already exceeds the imposed radiation density. Those examples fail the spectator assumption as well. **0/12** reach the frozen factor-two window. Even the other histories are prescribed backgrounds, without a Friedmann or entropy production solution. Varying the duration continuously could tune the yield. There is no prediction of 5.4. Both temperature and the conversion from k to mass use external standards. A metric with the same records remains admissible.
