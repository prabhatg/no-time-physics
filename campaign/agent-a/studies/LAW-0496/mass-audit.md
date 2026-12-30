# Independent mass audit · Which object was actually weighed?

I received the [decision record](gate.md) before the lead scores. [Calculation](masscheck.py) uses standard Python and the original 2005 constants. The hydride reformulation and channel subtraction are exploratory.

## A calibration trap

[Rainville et al., Nature 438, 1096–1097, Eq. 1](https://www.ill.eu/media/old_files/user_upload/ILL/3_Users/Scientific_groups/Nuclear___Particle_Physics/Highlights/e_mc2.pdf) test neutron capture **relative to deuterium**. Write x for a neutral target mass in u, y for the product, and H, D for neutral hydrogen and deuterium. The mass difference for isolated capture would be $x+n-y$. The neutron is calibrated from H + n → D + γ. The measured mass and energy combination in units of $m_u c^2$ is

$$
d=x+D-y-H,\qquad e=(h/m_u c)(1/\lambda_X-1/\lambda_D).
$$

On the nonlinear branch the neutron's rest energy cancels, too. Using the tabulated [neutron mass](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf) 1.00866491606 u as a second independent measurement here could feed the ordinary mass-energy relationship back into the test.

| Target | Neutral x + H − y, u | Product ion / hydride ion | Effective wavelength, pm | Reported $1-d/e$, units of $10^{-7}$ |
|---|---:|---:|---:|---:|
| ³²S | .00843729682(30) | .9997441643450(89) | .143472991(54) | +2.1 ± 5.2 |
| ²⁸Si | .00825690198(24) | .9997151241812(65) | .146318275(86) | −9.7 ± 8.0 |

Use D−2H = −.00154828629(40) u, deuterium .557341007(98) pm, and $h/m_u=3.990312716(27)\times10^{-7}$ m²/s as used in that report. With printed digits one obtains +2.202 and −9.513 in the same units, verifying the sign of the [abstract](https://doi.org/10.1038/4381096a) despite some secondary sources reversing the ratio. The quoted channels, without also counting their combination, give ordinary residuals +.404 and −1.213 standard errors. Absolute target anchors from [NIST Si](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=Si), [S](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=S) and [H](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=H) set the scales of nonlinear corrections. I reconstruct product and D masses from the experiment's mass differences to avoid replacing them with a later adjusted mass evaluation.

## Two mappings of the same comparison

Let $p=m_uc^2\delta/\hbar$. The positive branch gives the dimensionless rest value $F(x)=\arctan(px)/p$ from observed inertial mass x. The following sensitivity tests compare the **difference** $e-d$ using the local scale $e=d/(1-v)$ from reported residual v. For a modeled energy $e_m$, use $z=[v-(e_m-d)/e]/s_v$ near the standard limit. This is a local error model. For a gross failure compare energies directly. No many-sigma extrapolation is needed.

1. With independent neutral inertial masses use $e_m=F(x)+F(D)-F(y)-F(H)$. This is the literal neutral reading. It overstates how much is known. The measured trap ratio used a nearly equal **hydride** mass in the denominator. A nonlinear rest map changes the conventional conversion between atomic and molecular inertia.
2. Use the ratio R for the singly charged ions and approximate the hydride anchor $a=x+H-m_e$ with $m_e=.000548579909$ u. Hold the measured ion mass scale and the chemical energy correction fixed. At zero step the correction taking $a(1-R)$ to $x+H-y$ is about 3.56 eV for S and 3.19 eV for Si. The missing electron, polarization shifts and chemical energies were already handled in the quoted values. Add the **change** $F(a)-F(Ra)-a(1-R)$ to d. If D and H are direct inertial inputs, also add $F(D)-2F(H)-(D-2H)$. If the D comparison instead measures a nearly degenerate molecular pair, a stress test replaces $2F(H)$ by $F(2H)$, leaving the same zero-step calibration. This last case is illustrative. Neither treatment reconstructs the entire mass standards network.

| Inertial inputs assumed | S connected upper p | Si connected upper p |
|---|---:|---:|
| Neutral | $3.14\times10^{-6}$ | $2.92\times10^{-6}$ |
| Hydride ratio and independent D, H | $2.59\times10^{-5}$ | $4.71\times10^{-5}$ |
| Hydride and illustrative molecular D reference | $2.86\times10^{-5}$ | $5.36\times10^{-5}$ |

These are first crossings of the specified two-sided .0125 normal threshold on the small-step branch. The direction of the leading deviation reverses between mappings 1 and 2. The data cannot justify the strongest numerical ceiling without independent neutral inertia calibration.

## A stronger sign test with fewer shared inputs

Subtract sulfur minus silicon. Neutron and deuteron calibration and the free H terms cancel. For each ion pair,

$$
F(a)-F(Ra)=\frac1p\arctan\left(\frac{pa(1-R)}{1+p^2 R a^2}\right).
$$

The difference of these two releases switches sign near $p=.00976$ before eV-scale chemical corrections. At p=1 the modeled difference with those corrections is $-2.0671\times10^{-6}$ versus the observed photon value $+1.80403\times10^{-4}$ in units of $m_u c^2$. A positive shared change of photon calibration cannot fix the sign. The supplied hydride masses near 33 and 29 u, ordinary chemistry, reference standards, energy conservation without a Floquet sideband, photon propagation, and monotonic low-momentum branch remain essential. A radical change of the ion mass scale or of what an atom is upon binding requires a new reduction from instrument readings.

The reported central residual difference corresponds to about +7.41 eV. Adding the two propagated standard deviations linearly allows the worst correlation, 8.34 eV. A conditional .0125 crossing gives $p\lesssim8.02\times10^{-5}$ or $\delta\lesssim5.67\times10^{-29}$ s. Allowing a further 10 eV energy uncertainty as a sensitivity weakens this to $1.06\times10^{-4}$ in p. This uses the same data again, so no additional significance is earned.

[Dewey et al., Eq. 9](https://arxiv.org/pdf/nucl-ex/0507011#page=9) include recoil and discuss thermal-neutron and Doppler corrections. Published wavelengths are already effective binding-energy readings. In the stipulated walk the measured inertial mass leaves the leading quadratic recoil intact. At p=1, replacing it by the exact small-momentum walk dispersion at the rounded photon energies moves each cascade by about .001–.002 eV with fixed recoil masses. This is an order check. It cannot bound a change in the unknown inertia of intermediate states or in spectrometer physics.

A viable rival puts the discrete step only on constituents, with an independently generated composite dispersion. It can have quadratic coasting inertia and the observed binding-energy differences at the same time. It gives up the universal one-body composition rule. An independent mass comparison measuring both a neutral atom and its hydride across several binding energies would test that assumption.
