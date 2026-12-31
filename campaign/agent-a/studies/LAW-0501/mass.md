# Independent test of the two mass rules

[Gate](gate.md) · [Code and inputs](masscheck.py) · [Replay](masscheck.log)

**Verdict.** Both observed branches are light near resonance. The proposed arithmetic mass H would require an exciton almost as light as a cavity photon. Ordinary coherent mixing Q reproduces the mass scale. A separate moving-packet experiment challenges H even without a bare photon mass. Neither source supports precision odds between microscopic theories.

## A material and a spectral calibration

The cleanest comparison I found is the **zero-detuning observation** in W. H. Nitsche, [Algebraic Order and the BKT Transition in an Exciton-Polariton Gas](https://www.nitsche.mobi/2014/nitsche2014dis.pdf#page=52), Stanford dissertation (2014), Chapter 4, pp. 30–34, Figs. 4.3–4.5 and Table 4.1. It uses four 7 nm GaAs wells in an AlAs cavity at about 5 K. The cavity thickness varies across the wafer. The study fits the zero-momentum energies as a function of position, using a constant offset from out-of-band reflection minima to estimate the bare cavity resonance. The fitted exciton energy is about 1609 meV and full splitting about 10 meV. At degeneracy each ideal mode has photon weight one half.

The holdout is the **curvature** of each measured branch. The experiment uses the angular dependence of the reflected spectrum and separate parabolic fits. Its photon-mass proxy comes from the curvature of the out-of-band reflection minima. This requires equivalent photon masses in those auxiliary modes and the bare resonant mode. The two branch measurements and that proxy share angle and energy calibration. The weights come from a two-mode interpretation of the avoided crossing. No separate photon occupation was measured. No independent bare-mode run on the same resonator is available here.

The source text gives approximately twice the photon mass for each resonant branch. I used the single worked crossing reported in the caption. The indexed PDF text was available but a direct page image could not be retrieved. I could not extract the remaining position sweep or a covariance. Treat the ratio as approximate. I use $3.8\times10^{-35}$ kg as an illustrative photon mass at the approximate scale of panel c, with a wide sensitivity test. No conclusion relies on this being a precise reading.

For the material scale I use $m_X=0.1m_e$ as an order-of-magnitude assumption from Y. Sun et al., [arXiv:1508.06698](https://arxiv.org/pdf/1508.06698#page=6), pp. 5–6, on GaAs wells. Here $m_e$ is the free electron mass. The exciton input is its **in-plane translational mass**. It is neither the reduced electron-hole mass nor a rest mass. No transfer of precise parameters between wafers is assumed. I excluded Sun et al. Fig. 4 as an independent validation because its composition coordinate is obtained from the effective mass itself.

## The two branches provide an internal test

Write $r=m_X/m_C$ and p for the photon fraction of the lower branch. At the same momentum the upper branch has fraction $1-p$. Thus H implies $(m_L+m_U)/m_C=1+r$ at every p. In contrast, Q gives
$$
m_C(1/m_L+1/m_U)=1+1/r.
$$

| At resonance | H | Q | Approximate reported reading |
|---|---:|---:|---:|
| Lower mass in units of $m_C$ | 1199 | 1.999 | 2 |
| Upper mass in units of $m_C$ | 1199 | 1.999 | 2 |
| Sum of curvatures in units of $1/m_C$, after division by $\hbar^2$ | .00167 | 1.00042 | 1 |

The sum of masses would demand $r\approx3$ under H **even if the detuning were wrong**, assuming the two branches exhaust the mixing. At the nominal scale this would require $m_X\approx1.25\times10^{-4}m_e$. Even taking $m_X\ge.01m_e$ and $m_C\le8\times10^{-35}$ kg, H predicts an average of at least 57.43 photon masses. These ranges are stress tests. No confidence level is assigned. The two rules agree for pure modes or equal bare masses. In the immobile material limit Q still transports the mobile amplitude, while H would freeze both mixed branches.

A subtle control matters for any repeat. For the two-mode matrix the **sum of energies** is its trace, even if off-diagonal mixing depends on momentum. A common pair of momentum points therefore gives an exact sum of secant curvatures for parabolic bare modes. With $t=\hbar^2 k^2/(2m_C)$ and full splitting 10 meV, increasing t from .0001 to 4 meV moves the separate inferred masses from nearly (2,2) to (2.475,1.677) photon masses even in Q. The curvature sum remains 1.00042. Use matched momentum windows with identical linear fit weights. A mode-dependent fit aperture or diagonal dispersion correction can defeat this control. A common parabolic shift of both levels changes the curvature sum without changing the energy splitting. Calibrate the absolute spectrum as well.

Neither branch has a usable standard error for this comparison. For a future single aggregate log-mass test at two-sided size .05/3 and 90% Gaussian design power, a 10% departure needs combined log standard error below .02593, allowing for shared calibration and proxy error. The nominal H/Q separation only demands error below 1.74 in the same units. These are prospective design requirements.

## Independent spatial check

M. Steger et al., [Slow reflection and two-photon generation of microcavity exciton-polaritons](https://arxiv.org/pdf/1408.1680#page=7), Eq. 3, Fig. 3a and [supplement pp. 13–14](https://arxiv.org/pdf/1408.1680#page=13), follow a resonantly injected packet moving uphill, turning, then returning. I use the one-photon injection and its published trajectory fit. The two-photon injection is a different preparation. The observed acceleration magnitude is **36 mm/ns²** toward lower energy. The absolute launch position is extrapolated from the trajectory fit. The magnification is calibrated directly, so the offset can be discarded for acceleration. The quoted ±10 ps belongs to the lifetime. The acceleration lacks a reported error.

At the turning point the supplement gives detuning −7.4 meV, coupling 6 meV and about 75% photon fraction. Treating 6 meV as the off-diagonal g yields $p=(1-\delta/\sqrt{\delta^2+4g^2})/2=.7624$, consistent at this precision. For constant g and aligned bare gradients of 13 and 1.5 meV/mm the Hellmann–Feynman force magnitude is $F=p\,13+(1-p)1.5=10.125$ meV/mm using .75. The main text estimates 10.5. In a band with even dispersion the velocity vanishes at the turn, and the local acceleration is the force times inverse curvature mass. A trajectory-wide fit approximates this local value if composition and gradient vary slowly.

| Computation using p=.75 | Acceleration magnitude, mm/ns² |
|---|---:|
| H with the nominal material and photon scales above | .071 |
| Q copying the illustrative photon scale across wafers | 32.02 |
| Main-text approximate effective mass $5\times10^{-5}m_e$ and weighted force | 35.62 |
| Observed fit | 36 |

The 32.02 is exploratory because the cavities have different mirror designs, optical lengths and well counts. The 35.62 is a consistency check of the quoted effective mass. It does not independently validate its derivation. The weighted force and measured acceleration imply $4.95\times10^{-5}m_e$ and a Q-compatible photon mass of $3.38\times10^{-35}$ kg. The latter is an inferred requirement, excluded from forward scoring. Reversing the relative slope sign gives 9.375 meV/mm and 29.65 mm/ns² for the Q illustration.

**Robust constraint on H.** Take $0\le p\le.9$, $m_X\ge.01m_e$ and $|F|\le13$ meV/mm. For any positive photon mass, $m_H\ge(1-p)m_X$ gives $|a_H|\le2.29$ mm/ns². Reaching 36 in this force range would require $p\ge.99365$ even at the smallest assumed exciton mass. An unmeasured common potential could preserve the fitted detuning while changing the force. For H at the nominal inputs it needs an extra downhill gradient of about 5113 meV/mm. This is why independent gradients of both bare energies matter. A varying g can also exert a force. None of these stress intervals is a reported error bar.

These measurements use a driven cavity, its supporting crystal and mirrors, a calibrated spatial image and an external streak-camera clock. Momentum can enter the substrate, light escapes, and a packet centroid can move as a result of changing emission and outcoupling. A repeat should map both bare dispersions and linewidths, reverse the gradient and launch direction, and measure local motion on both branches at low density. Effective propagation inertia is tested here. No fundamental time scale, spatial metric, rest mass or gravitational coupling has been recovered.
