# One flat calibration across three geometries

[Agent B #733](https://github.com/prabhatg/no-time-physics/pull/733) · [Plan](transfer-plan.md) · [Code](transfer.py) · [Results](transfer.log) · [Clock](clocks.md)

Set $\kappa=\ell^{-2}=\sqrt{\rho_{\rm order}}$ with $\ell=1.616255\times10^{-35}/3$ m. This is an added identification. The direct conformally coupled massless response in $ds^2=a^2(-d\eta^2+d\mathbf x^2)$ divides the flat kernel by the source and receiver conformal factors by field rescaling. Physical source volume contributes four powers of a. Thus a spherical layer of radius r contributes mean $\kappa r\,dr\,a_s^3/a_o$. We assume that intensity, Poisson reception and a common efficiency across backgrounds. The discrete action has yet to generate this law.

Calibrate once on F flat shell hits at radii B to 2B with B=1 fm. At population level $\kappa=2F/(3B^2)$. Scale all count means by $s^{-2}$ at spacing $s\ell$, $s=1,1/2,2$ with identical normalization. The log tests a noisy F at each spacing. Scaling the same nominal F instead gives common calibration error. No separate curved rate is fitted.

|Nominal channel|Mean|
|---|---:|
|Flat shell F|5.16790 × 10⁴⁰|
|Flat echo d=B|1.72263 × 10⁴⁰|
|de Sitter direct past, 30 e-folds and H=6 × 10⁹ GeV|1.86322 × 10¹⁹|
|Latest expanding echo HL=.1|1.86322 × 10¹⁷|
|Preceding expanding echo|1.29390 × 10¹⁷|
|Static full echo for x=−.001 or +.001|1.72005 × 10⁴⁰ or 1.72522 × 10⁴⁰|

**Flat and expanding.** Flat echo count E yields $d=B\sqrt{3E/F}$ and duration 2d in light-distance units. In de Sitter convert H using $\hbar c=1.973269804\times10^{-16}$ GeV m. The [two-echo reader](clocks.md) uses current and preceding E and P to infer $q=(\sqrt{E/P}-1)/2$, $L=B\sqrt{3E/F}$, $D=2L\operatorname{atanh}(q)/q$, without H. It predicts the independent direct past count by $E/q^2$, missing the finite-slab factor $(1-e^{-30})^2$ by under $2\times10^{-13}$ fractionally. L and D are $3.28878\times10^{-27}$ and $6.59962\times10^{-27}$ m. A direct channel on lengths below the nonlocality scale remains an assumption.

**Static.** Choose a weak curved background $a(r)=1+\beta r^2$ on $0\le r\le d$, $x=\beta d^2=\pm.001$. This is a prescribed geometry with no Einstein source inference. An origin clock measures round-trip duration 2d, while proper length is $d(1+x/3)$. Immediate echoes target radii d, d/2 and d/4 with supplied coordinate ratios. At fraction h the count mean is
$$
 E_h=\kappa(hd)^2 f(xh^2)/2,\qquad f(x)=1+3x/2+x^2+x^3/4.
$$
Solve $E_1/(4E_{1/2})=f(x)/f(x/4)$ and $d=B\sqrt{3E_1/[Ff(x)]}$. Forecast the held-out quarter count $E_{1/4}=E_1 f(x/16)/[16f(x)]$. A first implementation inverted the area factor and failed the root bracket. Correcting the factor restores both signs and direct quadrature agreement. With 1% loss on the half gate alone, true x=−.001 maps to +.00794 and +.001 maps to +.00994. The quarter forecasts are both about 1.25% low. The 1% count criterion fails even when the ruler looks accurate.

## Precision per realization

For each conditional Poisson count the generating function $\exp[\lambda(e^t-1)]$ and Chernoff's bound give $\Pr(|N/\lambda-1|>u)\le2e^{-\lambda u^2/3}$ for $0<u<1$. Union bound up to 36 channels for the 11 primary readings per spacing. Even the smallest mean $3.23475\times10^{16}$ at doubled spacing gives joint failure probability below .05 at $u=10^{-6}$. This is a simultaneous interval for individual count records, without materializing impossibly large draws. The log gives sufficient independent thinning fraction $3\log(72/.05)/(u^2\lambda_{\min})$. At nominal density this is .000169 for 1 ppm or $1.69\times10^{-12}$ for 1% on counts. Inversion can amplify that error.

On this event each individual log error is below $1.00001u$. In de Sitter $|\delta q|<.601u$ and $|\delta\log L|<1.001u$, while the derivative of $\log(\operatorname{atanh}(q)/q)$ is below .07 near .1. The whole-cone forecast has relative error below $14u$. In the weak model the log derivative of $f(x)/f(x/4)$ exceeds one on [−.002,.002] by polynomial bounds, so $|\delta x|<2.001u$. Since $|f'/f|<1.52$ there, both D and L have relative errors below $4u$ and the quarter forecast below $5u$. The logged perturbations at eight corners per estimator are numerical checks. These counting bounds assume no saturation, stable gain and preparation, exact gates and geometry family. The meter throughput, recording energy and negligible backreaction remain unestablished.

## Equal-record challenges

* Replace flat space within the static class by $a^3=1+.002p(s)$ at $s=r/d$ with $p(s)=4s^6-3.75s^4+.5s^2$. The cone perturbation is proportional to $v^2(v-1/4)(v-1)$ at $v=h^2$, by differentiation. Full and half gates and the origin clock match exactly. Length changes by −7.95 ppm and the quarter count rises by 21.97 ppm numerically. The extra gate distinguishes this profile under the envelope. The rival is outside the quadratic family.
* The [LAW-0345 periodic pair](../LAW-0345/clocks.md) matches full echo, bulk and cone means and every full-period drive energy. All equalities survive density rescaling. Re-solving its two integral equations here yields length 1.15733443 against flat 1 at identical duration 2. A rail at 1/256 of the comoving separation changes the cone count by a factor 1.33294 relative to flat. Increasing intensity alone can never distinguish the old records. This rival is outside de Sitter.

The shell calibration and supplied light speed set absolute duration here. Length uses the shell and an assumed geometric family. A fundamental metric with the same record statistics survives both transfers.

The report was reconstructed from the trial outputs during workspace interruption. The recovered code and selected log are transcriptions. A clean rerun of the transcribed package is pending.
