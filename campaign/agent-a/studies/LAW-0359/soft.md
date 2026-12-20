# An electric record can predict the gravitational sign only while the pair remains intact

[Independent plan](softplan.md) · [Hard-ray evaluator](soft.py) · [Results](soft.log) · [Three-channel protocol](protocol.md)

**The counterexample.** At invariant energy 2 a primary mixed pair gives reduced plus memory +.8670. A charge-conserving secondary decay can give −.1868 with *the same two electric polarizations across the entire frequency band* along the specified line of sight. The gravitational sign therefore tests more than a branching fraction. The two histories can be distinguished by tracking the secondary vertex or changing the viewing direction.

This is an independent instrument test with an additional synthetic electric reading. It costs directional records and a radiation receiver. None of the three return probabilities supplies this reading. Conversely this calculation needs no reciprocity or line shape. The plan used the earlier endpoint laws and masses and the new energy bin, without new branching scores. It supplies a model of classical hard tracks after charge and direction are recorded. A coherent outgoing partial wave alone has no recorded axis. Actual radiation takes energy and can open additional channels. Use the approximation in which the radiation is a leading weak probe and its effects on the hard scattering are neglected.

## A transverse test with no mass tags

Use the [LAW-0357 conventions and references](../LAW-0357/infrared.md). Orient x toward the positively charged primary in the sky plane and observe along z. The reduced electric record is the *negative* transverse electric impulse times $4\pi R/e$. The gravitational record is $R\Delta h_+/(2G)$ with plus along x and cross along the diagonals. In the retarded far field a line lying in the sky plane contributes outgoing minus incoming terms

$$
 (A_x,A_y,H_+,H_\times)
 =\frac1{E_i}\big(q_i p_x,q_i p_y,p_x^2-p_y^2,2p_xp_y\big).
$$

A resting neutral source that gives up energy E contributes zero. If an incoming pump is itself a pair of beams with zero **total** momentum, the sum of their transverse stresses need not vanish. These terms and any moving support must be independently bounded or removed. For a two-body outgoing pair with masses $m_L=.0656413936337$ and $m_j=m_L$ or $m_H=1.25114250128$, define

$$
 x=\frac{E^2+m_L^2-m_j^2}{2E},\qquad y=E-x,\qquad p=\sqrt{x^2-m_L^2}.
$$

At exact transverse incidence $A_j=p(1/x+1/y)$ and $H_j=p A_j$, independent of which particle is positive. The charges are opposite in sign and the momenta are opposite in direction. This keeps the electric contributions additive. For each qualified conversion record E by the pump loss, the charge orientation and the electric amplitude $\widetilde A$. No speed or species label is used. Form

$$
 r_i=\frac{A_L(E_i)-\widetilde A_i}{A_L(E_i)-A_H(E_i)}.
$$

Then ideal $r_i$ equals the mixed indicator. An electric field measurement with this precision is effectively another species detector. Taking a raw field average over unknown random charge axes would erase the signal. A fixed wrong orientation gives $r=7.059$ for LL at E=2. A detector array with near-transverse coverage for every direction or a separate angular acceptance calibration is required. A single pencil beam selecting a few axes need not sample the full conversion distribution.

For $1.98\le E\le2.02$, each $A_j$ and $H_j$ is increasing. The energy $\sqrt{p^2+m_L^2}+\sqrt{p^2+m_j^2}$ and both speeds increase with p. The difference $A_L(1.98)-A_H(2.02)>.55705$ therefore bounds the denominator below. This applies to arbitrary correlations between energy, species and losses.

## Finite records and signs

The observer uses the real quadrature of the electric news at $|\omega|=.01$ relative to a supplied trigger, after accounting for known common transfer. Assume the reduced news J has $\int |u|\,|dJ|\le .3$ about that trigger, treating impulses as measures. The frequency error is at most .003 by $|e^{i\omega u}-1|\le|\omega u|$. This budget is independent information about the time profile. A long-lived parent may fail it. At viewing cosine $|\mu|\le m=.001$ each electric term is multiplied by $\sqrt{1-\mu^2}/(1-\mu v_i)$ for signed speed $v_i$. The multiplier lies between $1-m$ and $1/(1-m)$. As the ideal sum is at most two, the absolute field error with .002 relative gain uncertainty and .002 final support and offset allowance is bounded by

$$
 \delta=\frac{2m}{1-m}+.003+.002\left(\frac{2}{1-m}+.003\right)+.002 < .011013.
$$

Consequently $|r_i-I_i|\le b=.019769$ for the mixed indicator $I_i$. This treats gain errors as possibly shared. With retained mean r, clip $r\pm b$ to [0,1] to enclose the retained mixed fraction in $[l,h]$. With up to 2% missing among independently qualified conversions the full fraction lies in $[.98l,.02+.98h]$. The ideal transverse, zero-frequency **retained** mean gravitational reading is bounded by

$$
 (1-h)H_L(1.98)+h H_H(1.98)
 \ \le\ \overline H_+\ \le\
 (1-l)H_L(2.02)+l H_H(2.02).
$$

These are bounds on the same cohort or corresponding population means. The H target is the primary endpoint value, requiring independently calibrated gravitational gain, geometry and integration to compare to an actual receiver. Electric time-profile control alone gives no finite-frequency strain bound.

|Synthetic retained r|Mixed, retained|Mixed, all qualified|Mean primary H, retained|
|---|---|---|---|
|.45|.4302–.4698|.4216–.4804|1.4407–1.5299|
|.76404|.7443–.7839|.7293–.7882|1.0860–1.1784|

Values are rounded outwards. This rules out the rival **cohort** fraction at the first reading. For a prospective population test, start with 500 independent qualified conversions, including the missing records. Reject population fraction at most .45 if retained r exceeds $b+(.45+\sqrt{\log(20)/1000})/.98$ (about .5348). The true full-sample fraction must then exceed $.45+\sqrt{\log(20)/1000}$. The one-sided Hoeffding bound gives size at most .05. Failure to reject implies full-sample fraction at most the cut plus $b+.02$. At .76404 the miss bound is below $3\times10^{-16}$, conditional on the stated hard instrument bounds. The [log](soft.log) uses unrounded b. The displayed power rounds to one. Unknown selection of starts, substitutions for returns and a gain failure outside its bound invalidate this design. The primary systematics targets pass. No gravitational telescope sensitivity or actual event rate follows.

## A conserved rival with identical electric radiation in one direction

Take a light positive particle traveling along x and a negative heavy particle traveling toward negative x. In the heavy rest frame let the heavy particle decay into three light particles. Give the two negative particles energy $d=(m_H-m_L)/2$ and opposite y momenta $\pm k$ with $k=\sqrt{d^2-m_L^2}$. The positive particle stays at rest. Their total four-momentum is $(m_H,0,0,0)$ and charge is −1. Boost into the pair frame. A daughter of rest-frame energy t has pair-frame energy $yt/m_H$ and momentum component $-pt/m_H$ along x. Thus every daughter has the heavy parent's x velocity, their charges sum to its charge, and their y currents cancel. At the common vertex the **change** of both electric polarizations and of gravitational cross is exactly zero. The longitudinal part of plus is also preserved by energy conservation, but the y pressure adds

$$
 \delta H_+=-\frac{2k^2m_H}{dy}.
$$

This correction is −1.05379 at E=2. The charged primary record still gives $A_x=1.430217$ and $A_y=0$. The entire decay vertex contributes zero electric news toward z even after an arbitrary delay. The plus news acquires a phasor $\delta H_+\exp(i\omega u_d)$ at retarded delay $u_d$. Reversing both charges and the primary orientation gives the same conclusion. These hard rays are a kinematic possibility, requiring a new open channel. They do not predict the secondary lifetime or angular probability. Conditioning on exactly this phase-space point would be singular, but nearby configurations preserve the sign reversal within nonzero electric tolerances by continuity. Such secondaries are outside the stable three-channel hypothesis.

A separate pump challenge leaves the primary tracks intact. A neutral support at rest can spend an additional .2 units of stored energy on two opposite neutral massless packets of .1 each, emitted along x or y. Both conserve total momentum, have the same energy cost and give zero electric impulse. They shift plus by +.2 or −.2. An independently verified bound on all unobserved energy or its angular distribution is therefore essential. If the original finite pump is the only energy reservoir and its measured loss is exhausted by the pair, this rival is excluded. A common charge calibration alone cannot exclude it.

All readings use supplied metric propagation, energy and charge units, angular orientation, trigger times and a distance standard. Neither an absolute duration nor a length emerges from this experiment. The endpoint laws are classical Maxwell and linear gravity with prescribed matter. No quantum-gravity, universal nonlinear gravity or empirical discovery claim follows.
