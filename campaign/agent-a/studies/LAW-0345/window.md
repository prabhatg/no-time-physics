# Can the response select a nonlocality length before fitting dark matter?

[Forecast](window-plan.md) · [Arb arithmetic](window.py) · [All brackets](window.log) · [B #731](https://github.com/prabhatg/no-time-physics/pull/731)

**It leaves a broad interval.** Write $k=\ell_k$ for the nonlocality length, $\ell$ for the mean discreteness scale and κ for the invariant cone intensity. They enter different instruments. The earlier dark candidates were already public when this comparison was planned. Their values did not enter the weak or receiver bounds.

## 1. Averaged equation

Inherit the [LAW-0341 weak theorem and its assumptions](../LAW-0341/weak.md). Use a single four-dimensional Poisson order for source, detector and interval counts. For $t=1+\log(L/k)$, $C=42/(\pi^2\,0.12^4)$ use the conservative absolute RMS bound
$$
B=\frac{2\pi D}{\sqrt6 (\pi/24)^2}(k/L)^2(1/144+5t/12)
+C\left[10^9(\ell/k)^2+2\times10^5(\ell/k)^4(L/k)\sqrt t\right].
$$
Require $B<.05$ for **every** source scale $10^{-18}\le L\le1$ metre. Nominally $\ell=1.616255\times10^{-35}/3$ metre. The species screen uses the previous seven cases $\ell=1.616255\times10^{-35}\sqrt N/j$ with N and j in the log. Impose the [inherited collider scenario](../LAW-0340/scales.md) $k\le10^{-19}$ metre. No cross section translating this scalar equation into collider exclusion has been supplied.

Why just two L values? In log L, $B$ is convex. For the bias the second derivative has the sign of $1/144+5(t-1)/12$. For the last term the factor after division by itself is $1+1/t-1/(4t^2)>0$. In log k the bias has the same sign test and the last term gives $25+5/t-1/(4t^2)>0$. The middle term is convex in both variables. Thus the maximum over L is at an endpoint and the accepted k set is an interval. Arb brackets each crossing to $10^{-31}$ m by sign tests at both sides. Inward-rounded sufficient intervals are below.

|Class|Nominal k in m|Intersection for all seven spacing choices|
|---|---|---|
|Original uniform $D=10^8$|[1.40014e−26, 7.273843e−25]|[8.57127e−26, 7.273835e−25]|
|Two frozen bump pairs|[1.40014e−26, 1.5123926e−24]|[8.57127e−26, 1.5123922e−24]|

At 7 and 8 in units of $10^{-25}$ m, nominal B is .0464234 and .0601016 respectively. The latter misses the sufficient screen. For the [specific profiles](../LAW-0341/gain-plan.md) a sharper bound needs no new fitting. The fourth derivative of $(1-|x|^2/a^2)_+^5$ has multilinear norm bounded by $(240+2880+1920)/a^4$ by differentiating the quadratic argument. For $a\ge.12$, take $D=5040/.12^4$ in the Taylor remainder. This still dominates three times the sum of the lower derivative bounds $1,100,10^4,10^6$ used for the far Taylor polynomial. Leave the noise bound unchanged. Then B drops to .0112835 and .0146081. Both candidate lengths pass. The linear SD bound alone exceeds the aspirational $10^{-12}$ throughout both intervals, leaving this goal unresolved. Outside a certificate the actual error may still be small. These are deterministic bounds on a population RMS, with no finite synthetic order extrapolation or inverse stability claim.

## 2. Independent detector

The [invariant receiver shell calculation](../LAW-0344/receiver.md) constrains κ alone. Even **adding** $\kappa=1/k^2$ yields only $k\lesssim1.06839\times10^{-19}$ m as a sufficient threshold across both shell profiles, at 1 m with 1 mm aperture and 1 fm with equal aperture, for RSD .001 through $mL=1$ in natural units. The limiting profile is the fm ramp. The code repeats the two-term bound and checks its exponential remainder. At a fixed physical shell, linked Poisson RSD scales linearly with k for the massless drive. Independent κ can always evade this prediction unless k is measured separately.

For a second test use the [full spherical massless pulse](../LAW-0344/frame.md) between L and 2L, now at L=1 fm. In boosted integration variables the radial limits acquire a factor $1/(a+bz)$, $a=\cosh h$, $b=\sinh h$, z the angular cosine. Integration of its square over $dz/2$ yields $1/[(a+b)(a-b)]=1$. Thus at rapidities 0 and 26 the exact per-receiver count law is Poisson with mean $1.5(L/k)^2$. At k of 7 and 8 in the units above the RSDs are $5.71548\times10^{-10}$ and $6.53197\times10^{-10}$ in either frame. The prior .008165 used $\kappa L^2=10^4$. The lower noise costs over $2\times10^{18}$ expected arrivals here. For the proposed hidden particle $mL=\sqrt6 L/k$ is about three billion at 1 fm. **Neither receiver test certifies that massive channel.**

## 3. Conditional transfer to the relic

Assume the hidden mass relation $m=\sqrt6\,\hbar c/k$ with the [previous production inputs](../LAW-0344/relic.py), $\hbar c=1.973269804\times10^{-16}$ GeV m. For the inherited vacuum tensor spectrum use $r=2H_*^2/(\pi^2 M^2 A_s)$ with $M=2.435\times10^{18}$ GeV and $A_s=2.10\times10^{-9}$. Equate horizon-exit H to production H as an extra constant-H assumption.

|Prior fitted $m/H$|k in m|m in GeV|H in GeV|r|
|---|---:|---:|---:|---:|
|.1|8.01354e−25|6.03167e8|6.03167e9|5.92092e−10|
|.3|7.19635e−25|6.71660e8|2.23887e9|8.15774e−11|

The fits used ratio 5.4. A robust primordial vacuum tensor measurement above $10^{-9}$ rejects these two exact constant-H scenarios. Without a computed isocurvature spectrum and its correlations there is no quantitative ranking of observational sensitivity. The tensor test has the sharper threshold in this model. Arb encloses arithmetic conditional on the displayed inputs in the code, excluding production integration, cosmological and calibration uncertainty.

As an exploratory sensitivity check, hold $m/H$ fixed while allowing k across the nominal bump certificate. Number density scales as $H^3$, prompt entropy as $H^{3/2}$ and mass as H. Thus the prior abundance ratio scales as $5.4(k_{\rm fit}/k)^{5/2}$. It ranges from 1.10 to $1.34\times10^5$ for .1 and .843 to $1.02\times10^5$ for .3. The prior production normalization enters this illustration. Neither the detector nor the averaged equation fixes the observed ratio. An independent mass, rate and measured finite-profile bias would test the proposed common scale. Source size, clock units, expansion and conversion of event density into metres remain supplied. A fundamental metric reproducing the same records survives.
