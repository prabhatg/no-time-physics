# A bright microwave beam as a fermion-count test

[Protocol](gate.md) · [Independent reduction](beam.py) · [Output](beam.log)

I received the original hypothesis P, including the proposed ceiling, and no numerical result. I chose a terrestrial power-transfer experiment because a passive load measures delivered energy and the intervening path is open air. The selection is retrospective. Here the same microwave carrier, if made of freely travelling real pairs with only four constituent states per momentum, would have to carry **over 300 billion times** its permitted average intensity.

## The observable and the measured result

Primary source for both sites is C. T. Rodenbeck et al., [Terrestrial Microwave Power Beaming](https://doi.org/10.1109/JMW.2021.3130765), IEEE Journal of Microwaves 2, 28–43 (2022), [full text and figures](https://www.researchgate.net/publication/357321329_Terrestrial_Microwave_Power_Beaming). Numerical inputs are the reported measurements or apparatus settings listed below. No simulated beam map, transmitter rating or assumed antenna gain sets our primary lower bound.

* **MIT Haystack, pp. 30–31, 37–38, Figs. 7, 25–26.** A 10.5 GHz transmitter illuminated a 2.06 m by 2.19 m rectifying antenna 1,141 m away. Pulse duration was 1.638 ms at 50 Hz. The experimenters averaged 11 pulses and reported a mean in-pulse voltage of 215 V corresponding to 1.05 kW delivered to a light display. They separately found a peak of 1,030 W into a 30 Ω resistor during pointing scans. A calibrated antenna scan estimated 1,733 W of incident radio power in the display test. This gives a plausible 61% conversion efficiency, subject to polarization mismatch. The LED voltage-to-power relation is supplied by the authors. A later sentence prints 1.03 W in a hypothetical continuous-operation comparison despite nearly unchanged voltage. We do not use that sentence to infer measured power. The 1,050 W number is **in pulse**.
* **Blossom Point, pp. 29–30, 34–37, Figs. 16 and 21–23.** The transmitter operates nominally at 9.7 GHz and the receiving horn was calibrated at 9.73 GHz. Use the higher frequency in the bound. Four quadrants each measuring 1.02 m by 1.09 m gave 1,649 W across a 30 Ω load at 1,046 m. The authors estimated incident power of 2,265 W, for 73% efficiency. A horizontal configuration gave 1,581 W from 2,229 W. The authors describe typical maximum pulses of 1 μs at 604 Hz. Those are not independently confirmed for the exact highest-output scan. Its duty-averaged comparison below is illustrative. The waveguide feeds the transmitter. The kilometer-scale path used in this comparison is outside the guide.

Assume the measured electrical output comes from the incident microwaves, with no local supply or net depletion of stored energy over the measurement. For repeated pulses use the reported in-pulse average multiplied by the duty factor. This assumes representative repeats. The source supplies the field, the conversion and losses end in the load and apparatus, and the supports absorb recoil. A normally incident, fully absorbed beam with the Haystack **load-equivalent** power would give $P/c=2.87\times10^{-7}$ N. Actual angular distribution, reflection and recoil are unmeasured here. Voltage and power are read out. Particle number and individual impulse are inferred, not measured. There are about 17.2 million carrier periods per Haystack pulse.

## Why the Pauli ceiling is generous

Consider stationary incoming free channels at the receiver plane. One energy E and transverse momentum $p_\perp$ label one forward longitudinal solution per internal state. The group-velocity factor in the flux cancels the inverse derivative in the longitudinal density of states. The transverse disk has area at most $\pi E^2/c^2$. Therefore the number crossing per area and time per energy is at most $g\pi E^2/(h^3c^2)$. This already allows the entire incident hemisphere, unlimited angular spread, arbitrary energy sharing, both helicities and both species. One-body occupation eigenvalues of any fermionic density matrix lie in [0,1], even for entangled pairs. The count uses standard three-dimensional phase space and all accessible low-energy channels. A coherent standing-wave intensity maximum is not a direct count of transmitted states. We use integrated received energy and incoming flux channels.

For intensity I let J be the number flux. The P assignment is $J=2I/(h\nu)$ for a narrow band. At finite bandwidth use the number-weighted mean frequency of the incident quanta. For any positive cutoff L,

$$
LJ-I \le \frac{g\pi}{h^3 c^2}\int_0^L(L-E) E^2\,dE
=\frac{g\pi L^4}{12h^3 c^2}.
$$

Minimizing the resulting ceiling over $L>h\nu/2$ gives $L=2h\nu/3$ and $I_{\max}=4\pi g h\nu^4/(81c^2)$. The relaxed limiting distribution fills the disk at every energy below L, with mean energy $3L/4$. Pairwise energy matching, helicity correlations and exact null momentum can only further restrict these free states. A midpoint check of the limiting mean missed the $10^{-8}$ absolute tolerance at 4,096 bins by about $1.2\times10^{-9}$ and passed at 8,192. Both rows remain in the log.

## Finite aperture and duration check

As a sensitivity calculation impose periodic transverse sizes W,H and a counting interval T. A lattice cell around an allowed transverse momentum is inside a disk enlarged in energy by $D=hc\sqrt{W^{-2}+H^{-2}}/2$. With energy-bin spacing $\delta=h/T$, bound each term $(L-E_i)(E_i+D)^2\delta$ by the integral of $(L-E)(E+D+\delta)^2$ over the preceding bin. The first bin may extend below zero. Its extra contribution is at most $\delta L(D+\delta)^2$ from its original discrete weight. Thus with $u=(D+\delta)/L$ a safe multiplier on the continuum upper bound at the selected L is

$$F=1+4u+6u^2+12(\delta/L)u^2.$$

Using just one pulse for T gives 1.05831 at Haystack. This finite periodic model checks mode counting and is not a boundary theorem for arbitrary open antennas or evanescent near fields. The stationary limit uses time-averaged propagating flux. Treating the pulse train as periodic and averaging over whole cycles removes energy off-diagonal harmonics. The source is in the radiating near field of the large transmitter, not a plane wave in its far field. The hemispherical cap needs no plane-wave collimation, but does require a free propagation region, no hidden extra channels and an ordinary relationship between aperture and collected flux. Air, multipath and the receiving structure are laboratory inputs.

| Quantity | Haystack | Blossom Point, illustrative duty |
|---|---:|---:|
| Applied duty fraction | .0819 | .000604 |
| Area used, m² | 4.5114 | 4.4472 |
| Electrical power averaged over repeats, W | 85.995 | .996 |
| Load per area, W/m² | 19.06 | .224 |
| P continuum cap, W/m² | $5.561\times10^{-11}$ | $4.101\times10^{-11}$ |
| Ratio after finite allowance | $3.239\times10^{11}$ | $5.132\times10^9$ |

The result at Haystack would allow only $2.66\times10^{-10}$ W from that aperture after the finite allowance. Taking ordinary bosonic radiation with no Pauli cap allows the observed output at the quoted incident power. Both models permit darkness and dilute intensities, for example .01 of the cap. The experiment does not supply raw joint voltage, duty, polarization and aperture errors. No discovery probability or likelihood ratio is inferred. For a prospective two-sided Gaussian test with .025 split across two data comparisons and 90% power, a sufficient standard error for the Haystack load contrast is 22.75 W if all nonstatistical inputs are fixed. That figure is an experimental design scale only.

## What would evade it?

* The receiving area needed at the measured average output in the continuum calculation is $1.55\times10^{12}$ m². Even a square kilometer gives a discrepancy factor above a million. A compound stress with a thousandfold power cut, ten-thousandfold aperture inflation, double frequency, quadruple internal multiplicity and an extra factor of two on the ceiling leaves a factor 268. The result does not depend on resolving the reported LED typographical ambiguity.
* At fixed four-state multiplicity and measured pair count, the minimum kinetic energy at the measured number flux grows by the **cube root** of the continuum excess, about 6,998. A large negative interaction term would have to cancel at least 99.9857% of that kinetic energy. In such a strongly bound model the free-particle phase-space derivation itself may fail. With free modes and no cancellation, at least $1.30\times10^{12}$ internal states would be required even after the finite allowance.
* If an arbitrary other sector supplies the rest of the energy, retaining the entire measured load-equivalent energy as a budget for just a fraction of the nominal count gives a permissive continuum upper fraction $R^{-1/4}=.001307$ with $R=I/I_{\max}$. For a separate fraction that must itself carry exactly $h\nu$ per pair, the stronger bound is $1/R$. A change in the energy-to-count assignment, a species with many independent valleys, nonstandard phase volume or a collective mode need not obey these bounds.

The test excludes the specified free positive-energy real-pair interpretation in the stated laboratory bridge. It does not exclude collective bosons of fermionic media. It assumes the same low-energy speed c, a frequency calibration, Planck's constant, physical aperture and ordinary propagation geometry. It cannot establish their microscopic origin.
