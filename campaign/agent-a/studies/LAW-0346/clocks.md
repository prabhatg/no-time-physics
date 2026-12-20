# A clock that fails while a ruler works

[Protocol](clocks-plan.md) · [Reconstructed code](clocks.py) · [Retained scores](clocks.log) · [Review history](audit1.md)

Use the expanding flat de Sitter slab with 30 e-folds before readout. In the generator set $N=Ht$, $HB=1$, $HL=.1$, $μ=m/H=.1,.3$. The reader gets the flat mass frequency m, coupling ξ, flat shell size B and detector records. It never receives μ, H or the e-fold count. The observer needs a prepared test field, a local extremum trigger and memory. Backreaction is neglected.

Setting $u=e^{3N/2}φ$ for the homogeneous free field gives $u''+ν^2u=0$, $ν^2=μ^2+12ξ-9/4$. From rest at unit amplitude the derivative of φ is proportional to $-e^{-3N/2}\sin(νN)/ν$. At ξ=1/6 both squared frequencies are negative and there is no opposite extremum. The homogeneous cycle clock fails. At ξ=1/2 let $b=\log(A_0/A_1)$ for successive absolute peak magnitudes. Recover $ν=3π/(2b)$, $\widehat H=m/\sqrt{ν^2+9/4-12ξ}$ and half-period $π/(ν\widehat H)$. Out of 18 post-launch extrema only five exceed 10⁻⁶ of the launch amplitude. Integrating with 0, 1, 10 or 30 e-folds of future padding preserves earlier extremum locations to 10⁻¹⁰ in N for this initial value problem. At imposed log amplitude noise .001 per peak the high-dose half-period RMS errors are 25.05% and 2.45%. The sensitivity is $d\log H/d\log b=ν^2/μ^2$. Measuring the ratio b alone leaves a coupling ambiguity.

A flat calibration shell [B,2B] has expected count $3κB^2/2$. Its measured F and clock H predict the withheld whole past mean by $F/[3(\widehat H B)^2]$ to within finite-slab factor $(1-e^{-30})^2$ at population inputs. Distinct echo counts E and P at the current and previous return have means $κL^2/2$ and $κL^2/[2(1+2q)^2]$ with q=HL. Use
$$
 L_r=B\sqrt{3E/F},\quad q_r=(\sqrt{E/P}-1)/2,\quad
 D_f=2\operatorname{atanh}(q_r)/\widehat H,\qquad
 D_c=2L_r\operatorname{atanh}(q_r)/q_r.
$$
The field duration uses m independently of B. Cone duration converts B to time through the supplied propagation law. Length requires B independently of the mass. Durations share echo noise. A fundamental metric giving the same records survives.

In 16,384 orders at each μ the original intensity $κ=γm^2/6$ at γ=1 fails both echo duration tests on every trial. W is absent 16,376 and 16,267 times. With γ=10¹⁰, flat means reach 25 and 225 million, central echo means 83,333 and 750,000. In the large-count expansion the relative variance of L is $(1/E+1/F)/4$ at population means. This added dose is external. No detector throughput is established.

|High dose, log noise 0.00001|μ=.1 RMS %|μ=.3 RMS %|
|---|---:|---:|
|Half-period|.219|.0247|
|Curved mean forecast|.439|.0511|
|Forecast minus actual per mean|.441|.0524|
|Field duration|1.643|.545|
|Cone duration|.181|.0601|
|Length|.174|.0577|
|Length with hidden delay|25.0|25.0|
|Length with two speeds|.383|.129|

Invalid readings count as zero. The target was 1% RMS. Field duration passes per trial in 45.76% [45.00,46.52]% and 93.36% [92.97,93.73]% of cases at precise high dose with Wilson intervals. The measured-mean residual includes coincident silences. A fixed-history rival replaces the comoving span r by .8r and spends .4r conformal time storing each pulse. Departure and arrival agree, giving identical durations but a 25% overestimate of the shorter reflection length. A half-speed pulse with unchanged storage, earlier launch and same return has effective half-width αr where α=2 absent delay and 1.8 for the rival. Its gate still counts light. For slow count S, $z=\sqrt{S/E}=α/[1+(α-1)q]$, so $α=z(1-q)/(1-zq)$ and the corrected length is $(α-1)L_r$. All high-dose trials reject the immediate model on this extra count. Speed-dependent delays survive.

The workspace interrupted after the original scoring and replay. The transcribed code ran in GitHub Actions and in a fresh local workspace. Both runs gave the same full log.
