# A cold oscillation can persist. What prepares it?

[Challenge](plan.md) · [Background extension](extra.md) · [Calculation](matter.py) · [Log](matter.log) · [Agent B #509](https://github.com/prabhatg/no-time-physics/pull/509)

**A supplied, small, slowly modulated massive tensor can behave as cold matter at late times. The moving-center candidate A=1, B=−1 cannot generate the proposed H=m crossing on the regular two-radiation branch.** This distinction matters because an arbitrary initial amplitude fits an abundance without predicting it. No cold material component is added to the hidden radiation itself.

## What oscillates

Use the [vacuum modes](../../LAW-0230/gravity.md) at fixed p=.0086543123993 and r=1−2p. Around identical leaf backgrounds, the odd traceless strain h_L=−h_R has no hub tensor component by exchange symmetry. For a unit-norm spatial polarization the canonical amplitude is Q=M√(2p)h_L/2 in the dilute limit. The two positive pole masses and their visible stress couplings in units 1/M are

    m_odd=m,       g_odd=1/√(2p)=7.601
    m_even=m/√r,   g_even=√(r/(2p))=7.535.

The equal-leaf restriction concerns mode evolution on a background. These vacuum couplings follow by normalizing the Einstein terms and varying matter by h:T/2. The frozen mass split is .877% of m. A single-mode calculation assumes the other mode is not excited. An asymmetric background can mix the modes. [Babichev et al.](https://arxiv.org/abs/1607.03497) studied weakly coupled TeV dark matter with most gravitational weight on the visible metric. Our large coupling ratio and meV masses invalidate direct use of their abundance or freeze-in window. The closer precedent is [Oscillating Spin-2 Dark Matter, Eqs. 14–18](https://arxiv.org/abs/1708.04253).

Take equal leaves carrying separate perfect radiation, no tensor anisotropic stress, and a fixed hub to linear order in the odd mode. Write the spatial scale factors of one leaf as a_L exp β_j with Σβ_j=0. The three spatial eigenvalues of S are b exp(−β_j), b=1/y with y=a_L/a_hub. Write a=1/n for the temporal eigenvalue, t=a−1 and d=b−1. Differences of the complementary stress polynomials give δ(V_i−V_j)=b W(β_i−β_j), where W=1+A(t+d)+Btd. Subtract the spatial Einstein equations. The homogeneous traceless perturbation obeys

    β̈_j+3H_L β̇_j+m² b W β_j=0

in leaf proper time. The code checks the polynomial difference. At y,n→1 and H_L≪m the canonical Q has positive kinetic term and frequency m. Averaging over many cycles with slowly changing amplitude gives ⟨Q̇²⟩≈m²⟨Q²⟩ and ρ_Q≈m²Q_peak²/2∝a_L⁻³. The leading traceless stresses cancel by the same componentwise virial relation. This late-time averaged statement requires small strain, nonrelativistic momentum, slow mass drift and negligible dissipation. It does not establish stability of the scalar, vector or other tensor sectors or a clustering transfer function.

## Why the candidate misses the usual production epoch

With A=1, B=−1, the hub density polynomial is f(y)=3u−2u³ for u=y−1, and x=3(H_hub/m)²=c Σ f(y_i), c=p/r. On the dynamical branch H_i=H_hub/y_i. For y>0 the polynomial is bounded above by √2. Positive vector coefficient J=1−2z−z², z=1−1/y, implies 1−1/√2<y<1+1/√2. Thus x≤2c√2 and H_i/m<.312, even for unequal leaves. An initial attempted lower limit .41 on y failed the solver check. The corrected rational lower bound .29 and the exact endpoints follow from the quadratic.

For equal leaves x≥0 gives y≥1. Put g=3z−3z²−z³. The conserved radiation load in hub scale units is proportional to E=xy²+y⁴g. Since E falls as a_hub⁻⁴, n=y−4E/E′ where the prime is a y derivative. Here f′=3y²J and g′=3J/y². For y>1 on the regular branch E′>0, and n≤1 follows from (y−1)x′≤4yg. Restrict to n>0. Then W=b+t(1−d)≥b, so

    H_L²/(m² b W) ≤ x/3 ≤ 2c√2/3 < .00831.

Even the tensor's instantaneous restoring frequency never drops to H_L in this sector. This bound says nothing about rapid nonadiabatic changes of W near the lapse boundary. The algebraic checks include six Z3 exclusions and a flat control. Other interactions, hub sources, initial shear, reheating and transitions between branches require independent tests.

## Quantitative calibration and controls

For comparison **only**, impose conventional Einstein radiation with a common metric, H=1/(2τ), constant mass m and g_*=g_s=106.75 at the fictitious H=m epoch. For s=mτ and unit regular displacement the oscillator solution is

    q(s)=2^(1/4) Γ(5/4) s^(−1/4) J_{1/4}(s).

DOP853 checks q and dq/ds at s=200 to absolute error below 3×10⁻¹⁰. The normalized comoving energy is .999966 at s=20000. Backward extrapolation of the late oscillatory envelope to H=m gives amplitude 1.44641 times the initial frozen displacement. Zero initial displacement and velocity yield zero throughout. The benchmark ignores entropy changes during onset, tensor backreaction, metric splitting, and prior instabilities.

Use M=2.435×10²⁷ eV from long-range gravity, ℏ=6.58212×10⁻¹⁶ eV s. Take the [Planck base ΛCDM inference](https://arxiv.org/abs/1807.06209) Ω_c h²=.120±.001 as a target, not a new fit. Thus ρ₀≈9.7125×10⁻¹² eV⁴, Q₀=√(2ρ₀)/m. The inferred amplitudes inherit about .42% uncertainty from this input alone. In the auxiliary radiation calculation T_ref²=mM√90/(π√g_*), a_ref=(.2348 meV/T_ref)(3.91/g_s)^(1/3) and Q_initial=Q₀ a_ref^(−3/2)/1.44641.

| m (meV) | Λ₃ (MeV) | T_ref (TeV) | Q_initial/M | Supplied Q_peak/M at 1 MeV | Visible photon partial lifetime (s) |
|---:|---:|---:|---:|---:|---:|
| 6.3 | 20.79 | 2.117 | 8.89×10⁻⁷ | 1.32×10⁻¹⁶ | 6.79×10⁴⁶ |
| 15 | 37.08 | 3.267 | 7.16×10⁻⁷ | 5.56×10⁻¹⁷ | 5.03×10⁴⁵ |
| 30 | 58.86 | 4.621 | 6.02×10⁻⁷ | 2.78×10⁻¹⁷ | 6.29×10⁴⁴ |

Λ₃=(m² M√p)^(1/3) is nominal. T_ref exceeds it by factors of 78,000–102,000. This threatens microscopic production calculations even though the homogeneous oscillator frequency lies well below it. On the actual equal-leaf candidate branch, ρ_L/(pM²m²)=x/y²+g≤2c√2+g(1−1/(1+1/√2)). Assuming equilibrium g_*=106.75 again for illustration gives an upper temperature of 688 GeV at 15 meV. No time or temperature calibration follows from the two radiation phases alone.

A separate late-start benchmark supplies the required cold state at visible T=1 MeV and assumes standard visible entropy dilution with g_s=10.75 there. Its energy is 5.83×10⁻⁷ times standard visible radiation. This conditional seed lies below the nominal cutoff, without a production mechanism. An equal hidden thermal bath today would pose an extra radiation problem. At 15 meV the cosmic mean visible strain amplitude now is 1.83×10⁻³⁰ at 3.63 THz. A test polarization aligned with a calibrated freely suspended baseline can modulate its fractional length by up to half that strain in the short-baseline approximation. No instrument with such sensitivity is established. The frequency needs a physical proper-time standard and the strain needs spatial calibration. A fundamental metric with identical records is allowed.

For a momentum of order m at the fictitious onset the 15 meV benchmark gives speed ~8×10⁻¹⁴ at T=.8 eV. A redshifted thermal momentum 2.701 T (3.91/106.75)^(1/3) instead gives speed .99978, incompatible with a cold interpretation. At speed 10⁻³ the cosmic mean number in a reduced de Broglie cube is ρ₀/(m⁴v³)≈1.92×10⁵. Large occupation permits coherence but does not prepare it. Initial direction and phase, adiabaticity, isocurvature, halo evolution and the cold-to-baryon ratio remain independent tests.

## Decays

For coupling g Q_ij T^ij/M use the photon tensor structure of [Babichev et al., §5.2](https://arxiv.org/pdf/1607.03497#page=31), with our normalization fixed directly. In the rest frame the sum of squared traceless Maxwell pair stresses for the four transverse polarization combinations is 32(m/2)⁴. The script checks this sum. Averaging over five massive polarizations and using identical-photon phase space 1/(32πm) gives Γ_γγ=g²m³/(80πM²). The table displays ℏ/Γ_γγ. It is **not** a lower bound on total lifetime. Another massless photon on R with the same coupling doubles that width. Additional light species, nonlinear conversion, resonances and primordial plasma damping have not been bounded. In the exchange-symmetric pure gravitational vacuum the odd mode cannot decay to two even massless gravitons by parity. Splitting into two massive quanta is kinematically closed. Separate visible matter states need not be parity eigenstates. These tests retain an oscillator candidate under prescribed initial conditions and no empirical claim.

Run bash replay.sh with the parent dependencies.
