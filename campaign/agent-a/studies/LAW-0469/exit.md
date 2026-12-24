# Survival of B under charge exchange

[Agent B’s review #994](https://github.com/prabhatg/no-time-physics/pull/994) became available after the first checkpoint calculation. B reproduced LAW-0468 and independently checked the quartic scaling. Its proposed first gate requires a search for loss of **B**. The cold bounce in the main calculation starts in **A**. A long lifetime there cannot close the gate. The original [protocol](gate.md) and the earlier conditional calculations remain visible. This follow-up is exploratory.

**Decision. Stop universal selection at the survival gate.** There is an allowed transport model in which the ordered solution ends very quickly. There are also kinetic choices for which it survives the simulated sweep. The actual permeability is unknown. Neither a quench-rate-only abundance nor survival to today is established.

## Can a cold, isolated B split?

At q=12,375 the cold B energy per charge is about 0.98735 in units of $\mu$. Every configuration with $s=0$ costs at least one in these units. Indeed the cold potential is at least $f^2/2$ on A and $I/2+q^2/(2I)\ge q$. The same applies to a gas of free charged quanta, with a stronger free mass threshold. [exit.py](exit.py) continues B downward at fixed q, then fixes the central neutral field and solves for the frequency, recovering q as an output. This follows the branch through its turning point without interpreting failed Newton convergence as disappearance.

On the cold ordered branch sampled below 12,375, energy per charge increases as charge is removed. Thus a B fragment plus a nonzero A fragment costs more within this family. On two grids we also split the initial q between two distant stationary B fragments in 501 partitions from the branch minimum to a half split. The least excess energy is about 244 units of $v^2/\mu$. These channels cannot be spontaneous downhill decays of the isolated parent. This is an endpoint energy test, not a theorem about all nonspherical configurations, additional bound states or multiple interacting parents. In a pair of parents, unequal redistribution can already lower the energy as shown in [survival.md](survival.md).

## An open exit with no tunnel barrier

Take an ordered object at 0.75 GeV, close to the temperature of easiest activation from A. Condition on it already being present with q=12,375. Let a gas carry away charge and transfer energy by the detailed-balance exchange of [survival.md](survival.md). The gas acts as a large reservoir with zero charge chemical potential. With $x=\ln(T_0/T)$ use

$$
\frac{dq}{dx}= -\frac{a(R/\mu)^2(m_X+T)}{\pi H_1\rho^2}
 e^{-m_X/T}\left(e^{\mu\omega/T}-1\right),\qquad H=H_1 T^2 .
$$

Here a denotes the assumed sticking probability. The opposite flux enters the gas. In emission the bath supplies the difference between outgoing particle energy and the droplet's chemical energy. This is a classical downhill path in an open reservoir. Comparing its traversal time with a closed-system bounce avoids assigning a fictitious Euclidean action to dissipation.

Use three thermal profiles at 0, 0.4 and 0.75 GeV. Interpolate in squared temperature at equal fractional position between the turning point and starting charge, and in charge along each stable-side profile. The turning point of the connected B family is at q about 1,846 when cold and 1,857 at 0.75 GeV. The two radial steps 0.10 and 0.0625 differ by less than one unit. End the trajectory there or at 0.05 GeV. [Raw results](exit.log) include frozen-profile controls and a later starting temperature.

|Sticking a|Final normalized q|What stopped the run|Elapsed seconds|
|---:|---:|---|---:|
|$10^{-16}$|12,368|Cold cutoff|$1.11\times10^{-4}$|
|$10^{-13}$|6,363|Cold cutoff|$1.11\times10^{-4}$|
|$3\times10^{-13}$|1,846|B turning point|$1.29\times10^{-5}$|
|$10^{-12}$|1,850|B turning point|$7.42\times10^{-7}$|

The last time is the time to loss of the tracked quasistatic solution. It is **not** a measured decay time, nor does it include any dynamic delay near the fold. Quasistatic relaxation, dilution of the released charge, the Maxwell–Boltzmann closure and maintaining the thermal bath are assumptions. We did not evolve the final breakup or demonstrate that this route is fastest. There is no unconditional lower bound on retention from the cold saddle alone.

## Why no quench exponent is claimed

[Kibble](https://doi.org/10.1088/0305-4470/9/8/029) and [Zurek](https://doi.org/10.1038/317505a0) concern ordering and defects with a freeze-out scale. Here the measured concentration is an occupation of a metastable well. At the reference q the gap remains positive throughout cooling. A fixed-charge, fixed-bath two-state calculation with negligible reverse rate gives $p_B=1-(1-p_{B,0})\exp[-J/s]$ when the cooling speed is multiplied by s and J is the original integrated hazard. Even from pure A the log slope is $-(J/s)/[\exp(J/s)-1]$. It runs from zero to minus one. The measured powers four and three for barriers and actions do not specify a constant quench exponent. The region with 10–90% conversion from pure A is $J/\ln 10<s<J/[-\ln(0.9)]$ for the stated assumptions. [Z3](solver.py) checks rational interior and exterior speed examples. This is an algebraic diagnostic of the original rate model, not a fit.

[Landauer's bound](https://doi.org/10.1147/rd.53.0183) concerns logically irreversible erasure under specified thermodynamic conditions. Released binding energy is not a universal cost per bit. The [Coleman bounce](https://doi.org/10.1103/PhysRevD.15.2929) concerns metastable quantum decay. It cannot replace the transport test. LAWs 0412–0437, including 0419, 0425 and 0430, tested costs, growth and record arrows. A supplied metric still reproduces these records. Here the cooling law supplies time and the profile gradient and gas aperture supply length. A defect correlation length was not derived.

The first gate prevents proceeding to a fitted quench law, a cosmic fraction, or a claimed analogue of that law. The previously designed [laboratory test](lab.md) is for activation. The 207 Hz and 40.1 Hz signals of LAW-0468 belong to q=3,000, where the present calculation sees essentially no switching. They cannot be carried unchanged to the conversion interval.

**Parameter count.** In the reference fixed-charge rate calculation count seven supplied dimensionless physics inputs under this convention. They are the charged potential shape coefficient 1/2, mixed strength 1, neutral-to-charged mass parameter 1, neutral quartic ratio 1/3, $\rho$, $H_1\mu$ and $\nu/\mu$. q, endpoints in $\mu$ units and initial fraction add four preparation inputs. The permeability adds one more in the open comparison. The field content, variance model, signs, background and Markov law are structural assumptions. There is one conditional scale-free frequency ratio and zero independently measured constants derived. The numerical transition points depend on these inputs.
