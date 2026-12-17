# A hot plasma and an angular wave test different rates

[Full heavy calculation](heavy/README.md) · [Momentum-resolved kernel](resolved.py) · [Numerical table](resolved.log) · [Cooling test](opacity.py) · [Optical depths](opacity.log)

**At 537 TeV the seven heavy flavors are thermally accessible.** The color winding anomaly counts a signed sum. In contrast, scattering on distinguishable populated species counts the squares of their individual Yukawa couplings. Thus oppositely winding pairs that cancel in the anomaly can dominate the opacity. The charged D+L hybrid gives αₛ=.06138 and gρ=207.11 at this temperature, excluding the axion. At the same initial energy density as the half-energy simulation the bath temperature would be lower if all these states were populated. The quoted 537 TeV uses the old 106.75 benchmark.

## Resolve the incident axion momentum

Use the tree cross sections in the [heavy calculation](heavy/README.md). For a massless axion of energy p, let r=(E−q cos θ)/T for a bath target of momentum q and mass zT. In the absorption integral the relative velocity and angle Jacobian give, per target degree of freedom and in Maxwell–Boltzmann statistics,

    T³/(4π²) ∫₀^∞ dr r exp[−(r+z²/r)/2] σ(z²T²+2prT).

The exponent comes from the minimum target energy at fixed r. Cross the gluon Compton rate with multiplicity ratio 16, not just the 8 colors. For pair creation from a gluon the cross-section ratio is (36/16)β². The thermal average uses weight (p/T)² exp(−p/T)/2. Our first debug pass used 8 for Compton and obtained 563.58 H instead of 710.80 H. Including both transverse polarizations restores agreement to better than .001% at 537 TeV. The independent inverse calculation in [stress.py](heavy/stress.py) also agrees. The heavy integral bounds use Arb. The following momentum quadrature and root estimates are numerical.

For the axion itself keep final-state stimulation. Detailed balance gives gain/absorption = exp(−p/T). Thus the rate for a deviation of the occupation from equilibrium is absorption times 1−exp(−p/T). An absorption rate of 7169.56 H at p=m/2 falls to a **net 60.22 H**. Replacing the heavy dispersion mass squared by M²+4παₛT²/3 while keeping the vacuum Yukawa M/f reduces it to **.246 H**. The corresponding hard averages are 711 and 311 H. This deformation tests sensitivity to kinematics. It omits gluon spectral widths, collective modes, resummed vertices and off-shell processes. Neither limit is a prediction for all soft momentum. The need to separate soft and hard production also arises in [Bouzoud and Ghiglieri](https://arxiv.org/abs/2404.06113).

Integrate a dilute excess occupation with initial p=4529.66 GeV to T=2.5 TeV. Let F be the starting thermal fraction, with all remaining background stress prescribed spectator radiation. Use n=ln(Tᵢ/T)+ln[gₛ(Tᵢ)/gₛ(T)]/3, p=pᵢ exp(−n) and H from the sum of the adiabatic bath energy and spectator energy redshifting as exp(−4n). This normalization excludes the test particle from the background. The optical depth τ=∫(Γ_net/H)dn attenuates the excess by exp(−τ).

| Tᵢ, TeV | F | τ bare | τ shifted | Fraction left, bare / shifted |
|---:|---:|---:|---:|---:|
| 537 | 1 | 38.91 | .431 | 1.3×10⁻¹⁷ / .650 |
| 190 | .1 | 7.80 | .627 | .00041 / .534 |
| 150 | .01 | 2.09 | .249 | .123 / .780 |
| 50 | .0001 | .080 | .041 | .923 / .960 |

These are separate calibrations, without a fixed total density across rows. They probe attenuation in a known bath. They cannot be applied as a 60% perturbation with fixed temperature. [Transport](transport/README.md) includes heating and pressure changes but substitutes a thermal shape. The two calculations expose complementary limitations.

## Light matter and the last crossing

For the L doublet replace the color trace 4αₛ by 3α₂/2+αY/2 in the same tree integral. Use illustrative unbroken values .033 and .010. At 5 TeV this gives .671 H against 1.047 H from the colored species. For a partial light plasma estimate define U=αₛ³/(4π²f²), x=−t/s, and use the crossed [Graf–Steffen amplitudes](https://arxiv.org/abs/1008.4528) with massless external particles. The following cross sections omit final occupation factors.

* For a q→g q use U(2/x−2+x)/6 integrated on [1/4,3/4], with 72 target states.
* For a g→q qbar integrate all angles to get U/24 per Dirac flavor.
* For a g→g g integrate 3U(1−x+x²)²/[8x(1−x)] over the central interval. This includes the final identical-pair factor. The integral without 3U/8 is 2 ln 3−1+11/96.

Use massless target densities, 16 gluon states and six light flavors. These selected channels give .0509 H at 5 TeV. The local operator at 537 TeV is invalid. To exhibit one threshold dependence use the vacuum triangle with one spacelike transfer Q²=4pTux, where u is target momentum in T units times (1−cos θ)/2. The equal-mass opposite windings of Q and U cancel and leave D at 100 TeV. Integrating the scalar triangle over Feynman parameters gives the normalized form factor [asinh(Q/2M)/(Q/2M)]². Equivalently integrate 2M²/(M²+Q²ab) on a,b≥0, a+b≤1. Fold its square against 2u ln(1+exp(−u)) for the quark target and the above x kernel. The [single-channel absorption stress](opacity.log) at 537 TeV is .978 H for p=m/2 and .0304 H for p=3T. It is unsafe to extrapolate a contact operator to the remaining hot processes. See [thermal thresholds](https://arxiv.org/abs/2108.05371) and [resummed production](https://arxiv.org/abs/1310.6982).

| Number-rate prescription | Downward Γ/H=1 in TeV | Instantaneous thermal ΔN |
|---|---:|---:|
| Heavy QCD only | 4.968 | .02180 |
| Add L | 4.196 | .02218 |
| Add L and partial hard light QCD | 4.091 | .02222 |
| Multiply that light contribution by three | 3.808 | .02232 |

The partial hard contribution is a sensitivity diagnostic, not full screened QCD. The factor of three is an explicit alternative, not an error bar. These roots mix number-rate projections and neglect momentum-dependent freeze-out. The [likelihood](cosmology/README.md) uses the heavy-only reference. No fixed-temperature calculation establishes the approach to equilibrium from a coherent scalar state.
