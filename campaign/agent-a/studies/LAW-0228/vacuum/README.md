# Does energy conservation select a regulator for the vacuum?

[Primary freeze](plan.md) · [Endpoint follow-up](endpoint.md) · [Arb and Z3](guard.py) · [Results](guard.log) · [Replay](replay.sh)

**No.** Two causal responses to the same count increments conserve total energy and maintain nonnegative matter and vacuum. They disagree even if the instrument sees only the final vacuum density at a prescribed relative four-volume. The difference is whether an unapplied increment is discarded or retained as information.

## Local accounting in the homogeneous patch

Use the [LAW-0227 dynamical background](../../LAW-0227/vacuum/README.md). Let u=H₀Δt, a be the scale factor, h=H/H₀, f the observer's causal past four-volume divided by its initial value and s=f−1. In today's vacuum rms units, X is vacuum density, M is pressureless matter and T=M+X=C h². Set X₀=y=.7210138631, C=y/.685 and N=.1230803430709/(1.1776×10⁻⁶¹)⁴ as before. Matter may all exchange. For a unit-rate Poisson process P, the raw level is

    Y(s)=y+Z(s),       Z(s)=[P(Ns)−Ns]/√N.

The exchange and expansion laws in both models are

    dM=−3hM du−dX,      dh/du=−3M/(2C),      da/du=ha.

Evolve f in each model from the past-cone moments Iⱼ of LAW-0227 with I₀′=a³ and Iⱼ′=jIⱼ₋₁/a for j=1,2,3. Then f=I₃/I₃(0). The incoming stochastic process is indexed by volume, so keeping P identical need not keep the two coordinate times or physical cone histories identical. If the observer receives the completed past and current density, each rule uses only present and past inputs.

Write W=fX, K=fT and clip(z,K)=min(K,max(0,z)). The two rules agree before the first contact with a boundary.

* **Discard.** Reflect W inside [0,K] by the smallest necessary corrections. Equivalently dW=dY+dL−dU, where L and U are nondecreasing, and increase only on contact with 0 and K respectively. At an arrival replace W by clip(W_before+1/√N,K). Between arrivals follow the negative drift until zero, then hold there. The upper wall cannot overtake this drift in the tested window, as shown below.
* **Retain.** Set W=clip(Y,K) at every event and between events. The signed unapplied balance Y−W affects later transfers. This is a memory variable. It is not an additional source of energy. Any physical costs of maintaining that record have been omitted.

At every jump T is continuous, ΔM=−ΔX and 0≤X≤T. Thus neither rule can spend more energy than is available. The lower wall also forbids negative vacuum, an extra hypothesis beyond conserving total energy. Removing that lower wall changes the discrimination below. Neither rule derives the interaction from a microscopic matter action. Each assigns an exchange history to a single homogeneous region. No consistent synchronization across observers with different pasts has been constructed.

## Why both histories reach the test surface

**Analysis.** As long as h is positive, 0≤M≤C h² implies −1.5 h²≤h′≤0. Hence 1/(1+1.5u)≤h≤1. The contribution of newly formed shells to dimensionless volume is at least

    (4π/3) ∫₀ᵘ (1−exp(−v))³ dv,

because expansion is at most exponential at unit rate. At u=.716 this exceeds the entire initial volume. Old shells also grow. Through f=2, T is therefore at least T_min=C/(1+1.5×.716)²>.24470. The earlier breakdown is avoided by changing the response law.

For completeness, f′ is strictly positive on this window. Each old comoving shell initially has radius below 4 by the initial dust plus vacuum integral, and its radius grows at rate 1/a≥exp(−.716). Its contribution to f′ is at least 3 exp(−.716)/4 times its initial fraction. Thus dK/df=T−3fhM/f′ is bounded below by −6C/[3 exp(−.716)/4], far above dY/df=−√N. Between arrivals the discarded balance can never require a new upper correction. Both piecewise evolutions exist to doubling by integrating between the finitely many arrivals, with continuous clipping in the retained rule. This is an analytic construction at enormous N. We do not simulate 10²⁴² individual events.

## A distinguishing joint record

Hold S=1, threshold b=.10 for the primary test. Record the conjunction Y(S)<0 and W(S)>b. The retained rule gives probability zero. At the same f the discarded rule can carry fresh vacuum even when the accumulated target remains negative.

Consider the final interval of length Δ=S/10. Its moving upper wall is at least k=[1+.9S]T_min. Reverse the fresh centered increments over that block, R(t)=Z(S)−Z(S−t), 0≤t≤Δ. They have the same law as forward increments up to harmless jump conventions. If there is no upper contact then W(S)≥R(Δ), since lower corrections only add. After the last upper contact at s₀, W(S)≥k+R(S−s₀). Accordingly the event

    R(Δ)>b,   min R>b−k,   Y(.9S)<−R(Δ)

suffices. It uses only past increments at the time of the final record. The minimum is a proof device, not a required observation.

**Certified conditional bound.** For Brownian increments the density of the endpoint x>b above an absorbing floor −c is φ_Δ(x)−φ_Δ(x+2c), by reflection. Here φ_v is the zero-mean normal density of variance v. Multiply by Φ[−(y+x)/√(.9S)] for the independent earlier block. Take c=k−b−η with η=10⁻⁸. Integrate only up to 2, on 2,048 cells using the smaller endpoint weight and exact Gaussian cell masses in Arb. Transfer to the finite Poisson law as below. The resulting lower bound is **.05197636**. The 5% gate passes, and this is also a lower bound on total variation between the two joint record laws. For an independent symmetric 1% bit flip the prospective likelihood ratio for a positive report is at least 1+98×.05197636>6.09 for discard against retain. The common raw Poisson law alone cannot distinguish them.

## Removing access to the raw counts

**Exploratory after the primary result.** Test only W(1)≤b, where the argument is s=1, so W=2X. For the retained law this is precisely Y≤b since K>b. Its probability is Φ(b−y) up to the one-dimensional approximation error below. For discard take Δ=.025 and k=(2−Δ)T_min. With no upper contact in that block W is at least every reverse increment R(t). With a contact, one of the reverse increments must be ≤b−k to end this low. A union bound over these two alternatives, using reflection for the continuous Gaussian maximum and minimum and the finite-count allowance, gives

    Pr_discard(W≤b) ≤ 2Φ((b+η)/√Δ)−1 + 2Φ((b−k+η)/√Δ) + 10⁻⁸⁰.

| Threshold b | Discard upper bound | Retained probability, rounded | Alarm Bayes factor lower bound, retain over discard |
|---|---:|---:|---:|
| .10 | .488258 | .267295 | .55 |
| .05 | .254309 | .251106 | .98 |
| .02 | .104046 | .241647 | 2.20 |
| .01 | .053189 | .238538 | 3.92 |
| .001 | .007333 | .235758 | 14.02 |

The factor includes independent symmetric 1% bit errors and equal prior odds. Only the tightest tested threshold certifies a factor above ten. A constant X=y never crosses the tested low-density gate at doubling, so only false flags contribute in that case. These are prospective scores. No record was observed. A weak bound is inconclusive. The nested thresholds do not supply independent data.

### Finite-count transfer and information

Use a conceptual mesh of J=10²⁰ intervals for each final block. The one-step normal interval error at mean L=NΔ/J is at most (4×10⁶+100)/√L +20 exp(−49²/3) by the [Poisson grid estimate](../../LAW-0223/vacuum/README.md). Each section of the joint grid constraints in a single increment is an interval, possibly empty, including the extra condition on Y(.9S). Replacing increments independently one at a time costs at most J+1 such errors. For the primary lower bound, a Gaussian path staying above the tightened floor passes the grid test. To miss an intervening Poisson excursion across the actual floor would require a centered drop of at least η from a left grid point. For the endpoint test, use the converse comparison of grid events with relaxed Gaussian excursion bounds. With cell length d=Δ/J and ε=1/√N, either Poisson excursion costs at most exp[−η²/(2(d+εη))] per cell by the exponential martingale bound of [LAW-0227](../../LAW-0227/odds/README.md). The Gaussian version is no larger. The summed allowance for either calculation is below 10⁻⁸⁰. The table also rounds numerical values. Z3 verifies the finite scalar contact, clipping and expansion implications. The differential equations, reflection formula and path comparison are analytical.

For a prior mixture weight θ of the retained model across independent histories, with ideal event rates p_R,p_D and known flip rate e, a positive report has probability q=e+(1−2e)[θp_R+(1−θ)p_D]. Fisher information for θ is (1−2e)²(p_R−p_D)²/[q(1−q)] in the interior. For n independent preparations Hoeffding gives radius √[log(2/δ)/(2n)] on q at failure probability δ. Unknown state-dependent detection, an unobserved volume clock or poor calibration near zero can undo this separation. The calculation assumes precise thresholding before independent digital errors. For b=.001 the density cutoff is only .0005 in present rms units. It is not a bound for a noisy continuous density instrument.

The old signed-law test for a .10 change before 1% volume growth stays unchanged at the central initial point. Its stopping argument keeps both vacuum and dust strictly positive until that earlier stop. Thus passing the [earlier change test](../../LAW-0227/odds/README.md) does not select either regulator. Durations, lengths, normalization and the homogeneous expansion law remain background inputs. A fundamental metric with the same records is still allowed.
