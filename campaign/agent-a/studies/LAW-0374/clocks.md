# Predict recoil from a molecular clock and an atomic reference

[Plan](clocksplan.md) · [Arb calculation](clocks.py) · [Output](clocks.log) · [Composition calculation](force.md) · [Earlier recoil ambiguity](../LAW-0373/recoil.md)

**Proposed test.** At two field values compare two vibrational lines of the same molecule with a local electronic transition. Use those measurements to predict a change in atomic recoil, first for the same element and then for a different element. Keep both recoil readings out of the inference. A failure of the first prediction tests the clock, recoil and molecular descriptions together. The second also tests composition dependence. No experiment below has made this combined measurement.

## Matched records and energy

Work locally in $h_{ab}=\rho^{1/2}g_{ab}$, with $\sigma=d\phi/M$ and reduced Planck mass $M$. Use angular frequencies. In an adiabatic, spatially uniform patch, assume fixed low-energy electromagnetic coupling, $c$ and common $\hbar$. Use an electronic line $A$ proportional to $m_e$, neglecting reduced mass, nuclear size, environmental shifts and relativistic changes beyond the fixed atomic coefficients. Use $d\theta=A\,d\tau_h$ as the protocol coordinate. A Ramsey measurement against a comb multiple $r_j$ records a fringe with argument
$$
 \int(\omega_j/A-r_j)\,d\theta+\delta_j .
$$
Measure both quadratures and track fringe order. The source and analyzer phases, pulse shifts $\delta_j$, comb ratios and any optical link must be controlled independently. Equal gates in counted electronic cycles suffice for a stationary comparison. Rapid oscillations can average to zero or alias between gates.

For recoil, let a two-beam grating transfer wave number $K$ with $Kc/A$ fixed. Use opposite initial velocities or reverse kicks to remove linear Doppler terms. For an initially resting atom in the same internal state,
$$
 \omega_r=\frac{\hbar K^2}{2M_{\rm at}},\qquad
 \frac{\omega_r}{A}=\frac{\hbar A}{2M_{\rm at}c^2}(Kc/A)^2 .
$$
Two counterpropagating photons, one absorbed and one emitted, have summed wave number $K$ and difference frequency $\omega_r$ on resonance. The beams lose energy $\hbar\omega_r$ and momentum $\hbar K$. Treat the grating drive and mirror supports as part of the apparatus. For each vibrational excitation a two-photon process must also supply the gap and any net recoil. For identical nuclei a Raman process can avoid a forbidden electric dipole line. Neither phase coherence, a detectable matrix element nor an available laser follows from these kinematics. With a slowly varying field an occupied eigenlevel also exchanges energy $dE_n=\partial_\sigma E_n\,d\sigma$ at fixed quantum labels, balanced by the field and its source. Include the stored light, electronic reference, work to reset and switching controls in any closed experiment. A common phase generator for mechanical energy and optical phase matching are assumptions.

## Prediction and falsifiers

Use a synthetic homonuclear molecule without rotation. In electronic units the nuclear kinetic term is proportional to $m_e/M_N$, with $M_N$ the bare nuclear mass. For an unchanged potential in these units the small-oscillation frequency scales as the square root of this ratio. In a harmonic plus quadratic anharmonic spectrum take
$$
 E_n/(\hbar A)=a y t-b y^2 t^2,\qquad t=n+1/2,\qquad
 y=\sqrt{(m_e/M_N)/(m_e/M_N)_0}.
$$
With $L_j=\omega_{0j}/A$, the combination $3L_1-L_2=a y$ removes the quadratic term exactly. Let $V$ be that combination divided by its baseline, hence $V=y$. Write $Q$ for the normalized recoil-to-electronic ratio. With $M_{\rm at}=M_N+Zm_e$ and baseline electron fraction $f$, 
$$
 Q_{\rm same}=\frac{V^2}{1+f(V^2-1)}.
$$
This same-element relation holds for arbitrary common mass histories satisfying the assumptions. **It alone cannot identify the scalar model.** In particular a uniform rescaling of every mass yields $V=Q=1$, and an electronic-to-electronic comparison alone is blind in this approximation.

For the second element assume constant local nuclear slopes $q_j=\partial_\sigma\ln M_{N,j}$ and $m_e\propto e^\sigma$. A strontium measurement fixes $\Delta\sigma=2\ln V/(1-q_{\rm Sr})$. Predict
$$
 X_j=V^{2(1-q_j)/(1-q_{\rm Sr})},\qquad
 Q_j=\frac{X_j}{1+f_j(X_j-1)}.
$$
Use the [Damour–Donoghue charges](https://arxiv.org/abs/1007.2792) as in the force calculation. Set $f=0.00055 Z/A_{\rm mass}$, $q_{\rm at}=2/9+(7/9)(Q_{\hat m}+Q_{\delta m}+Q_{m_e})$, and $q_N=(q_{\rm at}-f)/(1-f)$. The factor $2/9$ describes the assumed three-flavor QCD scale. Setting the whole nucleus equal to that scale would instead give $\partial_\sigma\ln V=7/18$. Treat the charges as local slopes and their exponential continuation as a synthetic benchmark. Electron binding, nuclear structure uncertainties, nonadiabatic motion and electromagnetic running above the reference scale are omitted.

| Reading | Log slope at baseline | Fractional shift for $\Delta\sigma=10^{-6}$ |
|---|---:|---:|
| 88Sr₂ combination $V$ | 0.356112 | $3.56112\times10^{-7}$ |
| 88Sr recoil $Q$ | 0.712055 | $7.12055\times10^{-7}$ |
| 87Rb recoil $Q$ | 0.712108 | $7.12108\times10^{-7}$ |

Both signs of the synthetic step close in the numerical enclosures. The difference between recoil shifts is only $5.27\times10^{-11}$ for the positive step. It is a model output with no demonstrated theory accuracy at that scale. A universal nuclear slope leaves a smaller electron-fraction effect. Compare $Q$ after correcting for $f$ to isolate nuclear differences. The test needs a nonzero variation. An unchanged ratio does not fix $d$ for an unspecified scalar history.

* **A third line matters.** Add $+c_3 y^3t^3$ with $a=1,b=.01,c_3=.0001$. The two-line combination now gives $ay-23c_3y^3/4$. Even after baseline calibration the resulting Sr recoil prediction misses by $-8.19\times10^{-10}$, larger than the species contrast. Adding $23(L_3-3L_2+3L_1)/24$ before normalization cancels this cubic exactly. Higher terms remain. The actual [Sr₂ molecular clock](https://doi.org/10.1103/PhysRevX.13.011047) and [2026 halo study](https://doi.org/10.1103/6148-4lbn) probe real potentials. Their highly excited levels cannot be assigned the synthetic harmonic sensitivity.
* **Optical calibration can erase the signal.** An unrecognized factor $Q^{-1/2}$ in $Kc/A$ removes the recoil drift exactly. In the positive Sr case a fractional change of $-3.56\times10^{-7}$ suffices. Monitor beam angles, phase fronts, frequency sum and difference and vary kick number. Independently check the transfer of energy and momentum. In the 0373 split-phase convention the inferred recoil is additionally multiplied by the normalized curvature $x_k/x_p^2$. Mechanical closure or an independent bound is needed. Counting cycles alone cannot supply it.

## Independent experimental screens

These are transformations of published slow-drift estimates. Quoted uncertainties propagate the experimental errors with the selected theory coefficients held fixed. Use $k_p=1-q_p=0.74177$ from the free nucleon approximation $q_p=2/9+(7/9)(.048-.0017)$ in [Damour and Donoghue, equation 64](https://arxiv.org/pdf/1007.2792). Assume equal light-quark slopes, omit strange response, and distinguish the conventions for the mass ratio.

| Published quantity | Model derivative per $\sigma$ | Inferred $\dot\sigma$ per year |
|---|---:|---:|
| [Shelkovnikov et al.](https://doi.org/10.1103/PhysRevLett.100.150801), SF₆, $d\ln(m_p/m_e)/dt=(-3.8\pm5.6)10^{-14}$/yr | $-k_p$ | $(5.12\pm7.55)10^{-14}$ |
| [KRb comparison](https://doi.org/10.1038/s41467-019-11761-1), inferred $d\ln(m_e/m_p)/dt=(.30\pm1.0)10^{-14}$/yr | $k_{\rm KRb}=.71331$ for the reduced-mass response | $(.421\pm1.40)10^{-14}$ |
| [Lange et al., Table II](https://doi.org/10.1103/PhysRevLett.126.011102), derived $d\ln(m_p/m_e)/dt=(-8\pm36)10^{-18}$/yr | $-k_p$ | $(1.08\pm4.85)10^{-17}$ |
| Same study, direct Yb⁺ E3/Cs ratio drift $(-31\pm34)10^{-18}$/yr | $-k_p$ if $g_{\rm Cs}$ fixed | $(4.18\pm4.58)10^{-17}$ |

The [SF₆ analysis](https://arxiv.org/abs/0803.1829) uses electronic H/Cs information to control the Cs reference. This row assumes S and F masses follow the proton, a coarse approximation. The KRb conversion instead interprets the published effective ratio as a reduced-mass measurement. With mass numbers for the weights,
$$
 k_{\rm KRb}=1-(87q_{41\rm K}+41q_{87\rm Rb})/128.
$$
The authors' $K_\mu=-14890(60)$ gives a leading raw fractional slope of about $-10621$ per $\sigma$, assuming their potentials and negligible residual reference and hyperfine response. Their microwave transition connects near-degenerate levels on different potentials. The enhanced coefficient cannot be used for ordinary vibrations. Under a common linear drift across different years and independent Gaussian experimental errors, SF₆ minus KRb differs by 0.61 standard errors. KRb minus direct Yb/Cs differs by 0.30. No drift detection follows.

The last two rows reuse measurements. Lange et al. used additional constraints on $\alpha$ and light-quark response in the derived row. At fixed $\alpha$ the **direct** E3/Cs slope is $-k_p-\partial_\sigma\ln g_{\rm Cs}$ at leading order. The dimensionless nuclear magnetic moment can vary when $m_q/\Lambda_3$ varies. A slope $-k_p$ for that moment hides the direct drift entirely. Setting it to zero is a benchmark. The published Yb E3/E2 drift $(-6.8\pm7.5)10^{-18}$/yr is compatible with the leading optical null. More precise [2026 optical ratios](https://www.nist.gov/publications/optical-clock-frequency-ratios-uncertainty-32-10-18) alone do not supply a leading mass-sensitive channel.

**Annual benchmark.** For an unscreened long-range canonical scalar let $U=-GM_\odot/(rc^2)$, $\Delta\sigma=2d^2q_\odot\Delta U$ at leading order, and take $q_\odot=.26$ illustratively. The signed perihelion cosine coefficient of $U$ is $-1.65\times10^{-10}$. The direct E3/Cs amplitude with fixed nuclear moment is $+6.36\times10^{-11}d^2$. [Lange et al., page 4](https://harvest.aps.org/v2/journals/articles/10.1103/PhysRevLett.126.011102/fulltext) report $(-7\pm72)10^{-18}$. Using absolute center plus 1.96 errors gives a conservative conditional screen $|d|\lesssim1.53\times10^{-3}$. For $d=10^{-6}$ the predicted Sr vibration and recoil amplitudes are $-3.06\times10^{-23}$ and $-6.11\times10^{-23}$. The synthetic step above is a response test far beyond that annual signal. Screening, finite range or unknown magnetic response invalidate this conversion.

The protocol measures phase ratios in counted cycles. The electronic and molecular dynamics, work standard, equality of phase scales and relation of optical wave number to frequency are supplied. The annual comparison additionally uses a background orbit and clock. No spacelike baseline is inferred. A fundamental metric reproducing the same records remains allowed.
