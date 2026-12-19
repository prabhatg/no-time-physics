# Two thermal spectra predict a shared mechanical response

[Protocol](transfer-plan.md) · [Grid](contact.py) · [Search results](contact.log) · [New temperatures](exchange-plan.md) · [Independent scores](exchange.log) · [Proofs](Contact.lean)

## Contact law

Compare the same pair of apparatuses with the thermal link closed to heat flow or open. At reference length one and common β let $v_i={\rm Var}(H_i)$, $z_i={\rm Cov}(H_i,A_i)/v_i$, $A_i=\partial_L H_i$. Require $v_i>0$. The two states are initially uncorrelated, and the link can exchange entropy with negligible interaction energy. Keep the same supports in both experiments. In isolation each has fixed entropy. In contact only the sum is fixed. Subtracting the [curvature formulas](mechanism.md) gives

$$\boxed{K_{\rm sep}-K_{\rm shared}=\beta\,\frac{v_1v_2}{v_1+v_2}(z_1-z_2)^2.}$$

The change is nonnegative and cancels every unchanged length-only support term, even a cubic rival. It vanishes for identical slopes. It can also be derived by minimizing the quadratic free response to internal entropy exchange. This is a thermodynamic identity under the stated assumptions. The proposed test is to infer its magnitude in interacting chains from independent spectra and then measure mechanical work with a switchable thermal link.

For the frozen probabilities $p_i$ at the reference length define $G^2(L)=\sum_{ij}p_i p_j(E_i(L)-E_j(L))^2/2$. Then $G^2(1)=v$ and $\partial_L\log G|_1=z$. This follows from the pair covariance identity in [Contact.lean](Contact.lean) and first-order energy perturbation. Degenerate populations are equal. Thus the difference in slopes is the logarithmic strain response of a **ratio** of RMS transition energies. It requires many populated transitions and independent heat capacity or variance information. One transition per material will generally fail. For several independent sectors the loss is β times the weighted variance of z with weights v, using the unnormalized sum. An extra identical copy has no contrast against itself but changes its weight against other sectors.

## Search and two later predictions

[Grid data](contact.dat) cover n=4,6, β=.25,.5,1,2 and two masses independently stepping from zero to two by .25. A log-length change ±.001 in the two transition spectra predicts the loss within $1.68\,10^{-7}$ across all 648 settings. In 19 the sum was positive before contact and negative afterwards. Only one had both separate curvatures positive. It was found by searching. No statistical discovery significance attaches to that cell.

With six sites, electric mass 1 and color mass .75, fix the length and recalibrate the two supports for each starting temperature. Keep those supports unchanged when opening the thermal link.

|β|Electric K|Color K|Isolated sum|Loss|Shared K from displaced energies|
|---:|---:|---:|---:|---:|---:|
|.250 search|.002601|.001664|.004266|.009438|−.005172|
|.255 forecast|.003133|.002061|.005194|.009594|−.004400|
|.300 forecast|.009253|.006966|.016219|.010888|+.005331|

Both later signs pass. The inferred crossing β=.278340 is exploratory. Changing temperatures at fixed supports instead would generally move the equilibrium. These coefficients are in model energy per squared relative length.

![Two thermal protocols](switch.svg)

The .25 example has variances 12.86038 and 26.10998, slopes −.833275 and −.899466. Adding an unobserved rest contribution B=−.01 and refitting the supports makes the shared K positive, +.004828. This changes the sign while leaving the predicted *loss* intact. Adding one more equilibrating U(1) copy with the same spectrum and recalibrating gives −.007325. Neither result determines the cosmic dark matter abundance.

## Dynamics and conservation

Let x=L−1 and let s be the small entropy increment of subsystem one at the expense of subsystem two. The quadratic available energy is $K_{\rm sep} x^2/2+gxs+hs^2/2$ with $g=T(z_1-z_2)$ and $h=T(1/C_1+1/C_2)$, $C_i=\beta^2v_i$. Take unit positive inertia, a supplied time and linear relaxation $\dot s=-(gx+hs)/(h\tau)$ with τ=2. The mechanical equation is $\ddot x=-K_{\rm sep}x-gs$. Mechanical plus available energy decreases by $(gx+hs)^2/(h\tau)$ per unit time. Credit this to heat. Entropy generation is second order in the deviations. Frozen s=0 gives isolated angular frequency .065312. Passive relaxation gives the characteristic equation

$$(\lambda^2+K_{\rm sep})(1+\tau\lambda)=K_{\rm sep}-K_{\rm shared}.$$

For the discovered example the unique positive real root is .06403581. Time integration gives .06403574. For driven strain at angular frequency $1/\tau$ the in-phase and loss coefficients are −.0004532 and +.00471885. This single relaxation time is supplied, as in a simple thermoelastic model. [Lifshitz and Roukes](https://arxiv.org/abs/cond-mat/9909271) discuss departures from a single relaxation time. This is a homogeneous mechanical model with an external energy budget and no derived propagation speed.

## Independent record checks

[Pulse and length records](records.log) use 4096 preparations, independent Poisson counts with one million expected baseline ticks or marks per preparation. Under 1% imposed strain and equal exposures, the six-site m=1 lowest-transition log ratio changes by .000114 ± .000031 against .000161. The independent rod gives log length change .009925 ± .000022 against .009950. The four-site clock signal is smaller than its uncertainty. With pure hopping both clocks scale as inverse length and lose strain sensitivity. Unknown clock duration can be traded against clock rate, independently of the spatial mark density. Signal counts do not determine either absolute standard.

For the switch, a stronger synthetic instrument reads the frozen-weight RMS frequencies, with ideal counting noise only. At baseline exposure it gives slope difference .07147 ± .01562. The threshold for a sign reversal is .04450 given exact isolated curvatures and variances. The expected five-SE exposure factor is about 13. At 64 times baseline [simulation](exchange.py) gives .06453 ± .00195, inferred K=−.004704. These are idealized budgets. Thermal preparation, extracting a full spectrum, thermometry, detector disturbance and a precise independently calibrated isolated stiffness remain practical obstacles.

For the older equal-energy phase test, try a remote differential clock with randomized phase order, an independent gain reference and a matched dummy drive leaving the phase exposure unchanged while suppressing source coupling. With per-phase factors $1\pm e$, observed contrast becomes $(H+e)/(1+eH)$. To keep the absolute error below .01 at H=2.92, a sufficient bound is $|e|<.0013235$. [Synthetic on/off test](instrument.log) gives .000957 ± .000016 versus .000006 ± .000016 for the phase-only rival. A hidden response that also follows the coupling switch survives. No real source-blind detector or switchable terrestrial gravity source is claimed.

## Physical reachability after independent review

[The finite exchange test](reachability.md) limits all switch claims here. The isolated pair cannot exchange heat by a unitary commuting with its bare energy at the three tested lengths. Even with an external work supply the optimal closed-pair infinitesimal response retains the original populations. The equilibrium values and relaxation model above require additional physical resources.
