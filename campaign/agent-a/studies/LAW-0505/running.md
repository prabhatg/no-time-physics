# What if the same exchange also generates extra electrons?

[Initial test](running-gate.md) · [Independent calculation](running.py) · [Results](running.log)

I received the uniform saddle hypothesis and its electron/Planck calibration. The lead researcher suggested checking the running charge. I selected the OPAL interval and fixed the local protocol before extracting its values. The magnetic moment comparison is a subsequent exploratory check. Neither test uses the calculated absolute gauge stiffness. This gives the model the measured electric charge even if it fails to generate that charge.

## Physical assumptions and calibration

Block the four-direction one-component staggered field over a cube of side two. The 16 components can be arranged as a Dirac spin index of size four and a second index of size four, conventionally called taste. Explicitly use the sixteen independent ordered gamma products indexed by the four corner bits as a matrix basis. At zero momentum offset, the staggered derivative's signs are the signs of left multiplication by the corresponding gamma matrix, leaving the second index unchanged. The smooth vector vertex is taste diagonal and has unit charge on every copy. The loop counts all four. A highly selective source producing a single taste still probes the others through the common field. See the [FLAG review on staggered fermions](https://doi.org/10.1140/epjc/s10052-016-4509-7).

Thus **one unrooted field implies four Dirac tastes** in the near-free continuum description. This conclusion assumes deconfined, minimally coupled charged excitations with the electron gap and unsuppressed current down to low energies. It is not a theorem about the spectrum of the exact strong-coupling measure. A missing electron pole would itself defeat this proposed identification. An unrelated spin liquid does not have to match these data.

Use a Thomson-limit charge calibration independent of the magnetic anomaly. The [pre-2019 NIST-97 calculable capacitor and quantum Hall result, reported in CODATA 2006, Eqs. 265–266](https://arxiv.org/pdf/0801.0028#page=42) gives $\alpha^{-1}=137.0360037\pm0.0000033$. In the old SI, $R_K=h/e^2$ and $\alpha^{-1}=2R_K/(\mu_0c)$, with $\mu_0,c$ exact. It requires the conventional Hall plateau identification, ordinary macroscopic Maxwell response, a known unit of charge and a material realization with a calibrated occupied channel. Extra accessible species in the apparatus could challenge that interpretation. This use of the older direct electric measurement avoids using an adjusted value driven by the very magnetic moment being tested.

## Spacelike response

Define $Q^2=-t>0$, $\alpha(t)=\alpha(0)/(1-\Delta\alpha(t))$. For one electronlike taste, Feynman parametrization of the transverse Dirac bubble and subtraction at zero momentum give

$$
 P(Q^2)=\frac{2\alpha}{\pi}\int_0^1 dy\,y(1-y)
 \ln\!\left[1+\frac{Q^2 y(1-y)}{m_e^2}\right].
$$

Use $m_e=0.000510999$ GeV. No fitted constant in the inverse coupling affects the subtracted inverse slope once the electric vertex is calibrated. For other ordinary charged channels the positive current spectral measure gives a nonnegative change in P because $Q^2/[s(s+Q^2)]$ increases for $s>0$. A new frequency-dependent interaction could change the inference from scattering to P.

[OPAL, sections 2, 8 and 9](https://arxiv.org/pdf/hep-ex/0505072#page=27) compared the small-angle Bhabha distribution with a fixed-coupling simulation, fitting the rate ratio's slope versus log momentum transfer. Its overall normalization floats. The measured increase in $\Delta\alpha$ between 1.81 and 6.07 GeV² is $(440\pm58\pm43\pm30)\times10^{-5}$. The quoted lepton and full Standard Model expectations are .00202 and $.00460\pm.00008$ respectively. The experimental errors in quadrature give .00078186. Using the same Gaussian standard error, a one-sided .025 upper comparison gives .0059324, equivalent to 6.33 electronlike tastes alone. The numerical one-taste increment is .000936895. The asymptotic $\alpha\log(Q_2^2/Q_1^2)/(3\pi)$ agrees to a part per million.

| Hypothesis | Predicted change | Difference in experimental standard errors | Conditional log likelihood relative to the SM |
|---|---:|---:|---:|
| Published SM | .004600 | +.26 | 0 |
| Four electron tastes only | .003748 | −.83 | −.32 |
| Eight electron tastes only | .007495 | +3.96 | −7.80 |
| SM plus three extra tastes | .007411 | +3.85 | −7.38 |

The four-taste-only row passes this particular test. Eight or more copies already overshoot before adding other positive spectral weight. For eight copies a bias of .00156 in the extracted change would be needed to reach the upper limit. A standard error of at most .000955 suffices for 90% Gaussian power at size .025 for eight copies against a fixed design alternative centered at .00440. Including the SM expectation's quoted error for the last row gives a 3.83 standard-error difference, or 3.69 with OPAL's conservative uncorrelated-endpoint theory error .00023. These are conditional summary comparisons, without a joint likelihood for detector and theory parameters.

The critical instrumental caveat is that additional real and virtual pairs also change the scattering simulation. OPAL estimates an ordinary light-pair effect on the fitted slope below .00011, equivalent by Eq. 8 to .0000666 in the interval, much smaller than .00156. Multiplying this effect by an assumed species count is only a stress test. It does not bound the full bias from a new spectrum. A definitive recast would simulate all such channels, acceptance, other radiative terms, angular migration and luminosity normalization. The measured slope is differential and cannot be adjusted by simply fitting the overall event count.

## Magnetic moment, a separate test of the four-taste survivor

[Fan et al., Eq. 6](https://arxiv.org/pdf/2209.13084#page=4) measured $a_e=g/2-1=0.00115965218059(13)$ using a single-electron trap. A degeneracy in unobserved final states is unnecessary. For each extra electronlike taste the lowest-order vacuum polarization insertion in the anomaly is

$$
 \frac{\alpha}{\pi}\int_0^1(1-x)P\left(\frac{m_e^2x^2}{1-x}\right)dx
 =\left(\frac{119}{36}-\frac{\pi^2}{3}\right)(\alpha/\pi)^2 .
$$

The integral agrees with the [equal-mass result preceding Eq. 50](https://arxiv.org/pdf/0902.3360#page=21). It adds $8.46413\times10^{-8}$ per new copy. The minimum three extra copies add $2.53924\times10^{-7}$ already at second order. A check at 100 times the electron mass approaches the heavy limit $(\alpha/\pi)^2/(45\cdot100^2)$, illustrating how a lifted taste could decouple.

For a stronger check let $r=\alpha/\pi$, $n=4N$ or $n=1$ in the control. Use the [one-species coefficients, Eqs. 6–8](https://arxiv.org/pdf/1712.06060#page=3) and the [no-closed-loop three-loop coefficient, approximately .904979](https://inspirehep.net/files/062667f97258da6c0bc5c2745d7c3f22#page=5). To third order in minimal QED,

$$
 a_e(n)=r/2+[-.328478965579193+(n-1)(119/36-\pi^2/3)]r^2+c_3(n)r^3,
$$

$$
 c_3(n)=c_3(0)+n[c_3(1)-c_3(0)]+n(n-1)B,\quad
 B=\int_0^1 (1-x)[P(m_e^2x^2/(1-x))/r]^2\,dx.
$$

This follows by counting closed fermion loops. Two separate loops at third order can enter only as two bubble insertions. Renormalizing by subtraction at zero gives the square of the subtracted function. All remaining closed-loop terms are linear in n, hence fixed by $c_3(1)=1.181241456587$ and the no-loop result. Quadrature gives $B=.00255853$. This positive term and the positive difference $c_3(1)-c_3(0)$ increase the conflict. Rounding the quoted no-loop coefficient at the last place has negligible effect on the scale of this comparison.

| Minimal spectrum | Calculated anomaly through cubic order | Residual | Inverse coupling needed to fit anomaly |
|---|---:|---:|---:|
| One conventional electron | .001159652193 | $+1.24\times10^{-11}$ | 137.036005 |
| Four electron tastes | .001159916889 | $+2.65\times10^{-7}$ | 137.067324 |

The Hall uncertainty contributes about $2.79\times10^{-11}$ to the anomaly error. For four tastes the fitted inverse charge would shift by 229 parts per million, far outside the reported Hall calibration. Alternatively a compensating Pauli response of approximately $-2.65\times10^{-7}$ would be needed, or a net additional term near $-9093\,r^4$. This comparison does not have all-orders accuracy. It omits heavier species, electroweak and hadronic terms and higher orders, so no precise anomaly significance is claimed. A strongly modified vertex, different physical charge assignment or a gap for three tastes changes the calculation. A freely fitted Pauli coefficient can match the magnetic moment at unchanged Thomson coupling, but by itself leaves the one-loop vacuum polarization count open to a separate test.

The high-energy and low-energy comparisons share the identification of the charged species and are not combined statistically. Neither measures whether a clock axis was intrinsic. A conventionally timed, single-Dirac-species theory can reproduce these low-energy records. Selecting a clock or changing the common lattice spacing alone cannot remove the extra tastes.

