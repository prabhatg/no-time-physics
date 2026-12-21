# What the Cs and Rb recoil measurements constrain

[Precalculation plan](recoilplan.md) · [Exact inputs and Arb calculation](recoil.py) · [Output](recoil.log) · [0372 transfer model](../LAW-0372/phase.md)

**Conditional conclusion.** Relative to independently calibrated inertial masses and common optics, the two experiments measure one ratio of kinetic phase curvatures. They leave both internal slopes free. Even that curvature ratio can disappear if the mass standard responds to the same modification as the recoil experiment.

## Reduction to the measured quantity

Use angular frequency $\omega$ and wave number $\kappa$ for one free atomic state with mechanical momentum $P$, inertial parameter $m$, and internal offset $D$. Suppress the species label. Take the low-velocity, constant-slope limit of 0372,
$$
 \omega=\frac{x_i D+x_k P^2/(2m)}{\hbar_\gamma},\qquad
 \kappa=\frac{x_p P}{\hbar_\gamma},\qquad
 F=\frac{x_k}{x_p^2}.
$$
Assume the grating phase matches $\kappa\mapsto\kappa+K$, where $K$ includes the optical kick multiplicity with sign. The atom's free evolution then contributes
$$
 \Delta\omega=\frac{\hbar_\gamma F}{2m}(2\kappa K+K^2),\qquad
 \Delta v_{\rm group}=\Delta\partial_\kappa\omega=\frac{\hbar_\gamma F}{m}K.
$$
This extrapolation to wave packets assumes group propagation. Also imposing $v_{\rm group}=P/m$ independently would already require $x_k=x_p$. Requiring an isolated photon kick with $\Delta P=\hbar_\gamma K$ as well as exact phase matching already fixes $x_p=1$. The general reduction allows apparatus exchange. It does not impose both identities.

* [Parker et al., Science (2018)](https://doi.org/10.1126/science.aap7706) use Cs-133, Bragg diffraction and Bloch oscillations in a Ramsey–Bordé interferometer. The recoil term after velocity cancellation scales with the quadratic coefficient. Internal phases common to both paths cancel.
* [Morel et al., Nature (2020)](https://doi.org/10.1038/s41586-020-2964-7) use Rb-87. In the ideal differential Raman readout, a lattice kick changes the Doppler term by the Raman wave number times $\Delta v_{\rm group}$. A fixed internal transition frequency cancels between the two readings. This assumes the same effective curvature for the participating states, with known conventional corrections. State-dependent slopes, optical distortions or altered pulse dynamics would require fitting the original interferograms.

Write the published reduction as $H_X=g_X h_\gamma F_X/m_X$, with $g_X$ an effective response for residual optical, timing and analysis changes. Write the assigned atomic mass as $A_r(X)=\mu_X m_X/u$ in a common unit $u$. The dimensionless comparison is
$$
 R=\frac{H_{\rm Cs} A_r(\mathrm{Cs})}{H_{\rm Rb} A_r(\mathrm{Rb})}
   =\frac{(g\mu F)_{\rm Cs}}{(g\mu F)_{\rm Rb}} .
$$
In the usual reduction $\alpha_X^2=2R_\infty H_X A_r(X)/(c A_r(e))$, so using common reference inputs gives the same ratio of inferred squared fine-structure constants. Counting both comparisons would duplicate evidence.

## Retrospective numerical check

Use [CODATA 2022, Tables I and XXV, D3–D6](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf) as printed input measurements before global adjustment. Parentheses give standard uncertainties in the last digits.

| Atom | $H_X$ in $10^{-9}$ m²/s | $A_r(X)$ |
|---|---:|---:|
| Cs-133 | 3.0023694721(12) | 132.9054519585(86) |
| Rb-87 | 4.59135925890(65) | 86.9091805291(65) |

The central value gives $10^9(R-1)=2.33104204735$. For the first-order calculation sum the four squared relative errors, subtract twice the product of the relative mass errors times 0.1032, take the square root and multiply by $R$. Other covariances are set to zero. The box varies each input independently over the quoted halfwidth times the scale. Monotonicity gives exact corner bounds. This box has no assigned coverage probability.

| Error multiplier | Standard error, ppb | Offset / error | Linear Gaussian ±1.96 errors, ppb | Box, ppb, rounded outward |
|---|---:|---:|---:|---:|
| 1 | 0.434248 | 5.368 | [1.480, 3.182] | [1.650, 3.012] |
| 2.5 | 1.085621 | 2.147 | [0.203, 4.459] | [0.629, 4.033] |

The second line applies the [CODATA D1–D6 expansion](https://doi.org/10.1103/RevModPhys.97.025002) to these four inputs as a sensitivity check. CODATA chose the multiplier in response to inconsistent inputs. Neither line is a discovery statistic for species dependence. Repeating the two-input comparison also does not reproduce the global adjustment. The log records exact fractions and Arb enclosures of the numerical operations. The displayed uncertainty model and the physical interpretation remain assumptions.

If $g\mu$ is common and each species has just one slope $x_i=x_k=x_p=x_X$, then $F_X=1/x_X$ and $10^9(x_{\rm Cs}/x_{\rm Rb}-1)=-2.33104204192$ with nominal standard uncertainty 0.43425 ppb. Under that ansatz $h_{\rm Cs}/h_{\rm Rb}=R$. This result concerns effective neutral atoms. It supplies no absolute action or elementary-particle measurement.

## Rivals and a discriminating experiment

1. For each atom independently, change $x_i$ arbitrarily and take $(x_k,x_p)\mapsto(\lambda^2x_k,\lambda x_p)$ for positive $\lambda$. All displayed recoil formulas survive. A common rescaling of both curvatures also drops out of $R$. The script checks representative exact cases. Equal slopes for all atoms plus $g_{\rm Cs}/g_{\rm Rb}=R$ with equal $\mu$ reproduce the central value.
2. A concrete mass-calibration rival takes the ion Hamiltonian to be $F(-i\hbar_\gamma\nabla-qA)^2/(2m)$ in uniform magnetic field. Its cyclotron angular frequency is $|q|BF/m$. Conventional reduction assigns mass $m/F$ up to a common reference factor. If the neutral and corrected ionic masses inherit the same response, $\mu F$ is common and recoil loses all sensitivity to the split. This requires a particular gauge coupling and ionization and binding corrections. It illustrates the need to propagate a new model through the mass network. It does not assert this bias in the published mass evaluation.
3. In 0372 units, an autonomous visible mismatch $(d_E,d_p)$ can be canceled by stores of phase slopes 2 and 1 taking opposite mechanical increments $(-d_E,-d_p)$ and $(d_E,d_p)$. Net missing work and impulse vanish. Coherent reversal must erase any distinguishing store label. This construction at selected settings demonstrates a loophole in the closed-transfer inference. A working microscopic store model for the full optical sequences is absent.

A stronger test would independently balance mechanical impulses against optical wave-number changes, calibrate the inertial standard with a known response to $F$, and measure the same internal gap at two resolved recoil energies as in 0372. Monitor store labels between pulses or bound their translation charges, including the switching apparatus. Clock intervals and optical wavelengths remain supplied standards here. Recoil alone establishes neither temporal nor spatial emergence and allows a fundamental metric with identical records.

## Historical comparison and update checks

[Fischbach, Greene and Hughes, PRL 66, 256 (1991)](https://doi.org/10.1103/PhysRevLett.66.256) address distinct quantization constants and spacetime symmetries. Ballentine, *Quantum Mechanics: A Modern Development*, discussion of de Broglie diffraction, summarizes their electron/photon and neutron/photon comparisons at a few parts in $10^8$. I could verify the bibliographic record and abstract but could not inspect the full primary derivation. I use this secondary scale only for orientation. In the one-slope specialization $h_s/h_\gamma=1/x_s$ for $s=e,n$, so the fractional displacement reverses sign to first order. With independent slopes a neutron wavelength times group speed gives $h_\gamma F_n/m_n$. A Rydberg frequency additionally depends on how the Hamiltonian, electromagnetic charge and bound-state energy calibration are assigned. A frequency by itself cannot isolate $x_i$. Transferring either historical number to Cs or Rb would require a composite-body model.

[Battaglia (1993)](https://doi.org/10.1007/BF00675201) challenges the necessity of losing conserved quantities by proposing a generalized center-of-mass transformation for two distinct action constants. The issue can be seen directly. For an interaction $V(z_1-z_2)$ with $[z_j,P_k]=i\hbar_j\delta_{jk}$, the translation generator $P_1/\hbar_1+P_2/\hbar_2$ commutes with $V$, while $[V,P_1+P_2]=i(\hbar_1-\hbar_2)V'$. Conservation of a generator alone therefore does not establish conservation of an independently calibrated sum of mechanical momenta. The two requirements in 0372 are separate assumptions.

[Baublitz (1995)](https://doi.org/10.1007/BF02741296) revisits the neutron wavelength, quantum Hall and Rydberg evidence and reports compatibility with a single constant. I found no verified erratum to the 1991 paper. That search does not exclude later criticism. [Wavefront Mapping for Absolute Atom Interferometry (2026)](https://doi.org/10.1103/2c2j-qhkd) addresses a relevant optical systematic. [Roth's 2026 Berkeley thesis](https://escholarship.org/uc/item/0f28c5nh) describes improved instrumentation. I found no replacement pair of absolute recoil measurements in these updates. The [CODATA task group](https://codata.org/initiatives/data-science-and-stewardship/fundamental-physical-constants/) projects the next adjustment for 2027.
