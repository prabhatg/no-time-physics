# Which observer and which epoch see the peak?

[Design](plan.md) · [Follow-up](add.md) · [Evaluation](epochs.py) · [Output](epochs.log) · [Agent B #502](https://github.com/prabhatg/no-time-physics/pull/502)

**The peak can hide in a single rate measurement.** On the expanding radiation branch, one can tune the conserved split so that the left expansion rate agrees exactly with visible Einstein radiation at the same event where the curvature ratio reaches a local maximum of 1.22727. The agreement fails at neighboring epochs. This is a numerical existence example conditional on a particular short-distance Newton calibration. No known cosmic epoch is selected by the action.

## Local abundance and calibration

Use the [parent equations](../../LAW-0233/scalar.md) with h=H_hub/m, u=y_L, v=y_R, x=3h², t=e_L/e_R and l=(e_L+e_R)/p. Each site's proper radiation density in units M²m² is e_i/y_i⁴. The intrinsic density ratio is t(v/u)⁴. Small t alone can overstate how empty the observer's site is. These densities use the same mass units in each local frame. Comparing them directly would require inter-site metrology.

The table uses B's approximate peak locations with the exact parent fraction in row four. A separate implicit solver and left-scale finite differences check C_L. The last column assumes G_lab=G/p and V=3H_L²/(8πG_lab ρ_L). Its value equals xu²/[l t/(1+t)]. A general G_lab=gG multiplies that column by 1/(pg).

| t | l | C_L | Proper ρ_L/ρ_R | h | m/H_L=u/h | V |
|---:|---:|---:|---:|---:|---:|---:|
| .5 | 1.18 | .164 | .634 | .0513 | 21.38 | .0242 |
| 5/27 | 2.19 | .497 | .365 | .0643 | 16.89 | .0426 |
| .03 | 5.46 | .966 | .133 | .0867 | 11.99 | .153 |
| .00868 | 10.33 | 1.138 | .0669 | .107 | 9.48 | .401 |
| .001 | 35.33 | 1.275 | .0230 | .163 | 6.06 | 2.18 |
| .0001 | 1305.3 | 1.629 | .282 | .569 | 1.16 | 3.25 |

All six individual samples have positive numerical minimum eigenvalues of the [stated K,G,S₀,S₁](../../LAW-0233/certificate.md). This does not establish stability between samples. At t=.0001, ρ_L is about 28% of ρ_R. The reference amount ratio falls by a factor of ten from the preceding row while the proper ratio increases by a factor of twelve. At this point H_L/m≈.860 exceeds 1/√2 even though the hub ratio falls below it. Applying a de Sitter threshold to one arbitrarily chosen H would give conflicting verdicts.

### Can normalization and the peak coincide?

On this calibration, V=x/[x+3u(u−1)], so set u=1. This fixes x=(p/r)(v³−1), e_L/p=x and e_R/p=v²[x+3v(v−1)]. For each trial v, vary l at its own **fixed** t. Solving dC_L/d ln l=0 numerically yields v=1.9032208, t=.0027509906, l=18.920174 and C_L=1.2272725. The second derivative is −.08360. The four pointwise signs pass. V=1 by construction, yet at half and double a_L, V=.48063 and 2.15860. This matters because C_L=d ln V/d ln a_L for constant g. A rate and pressure measured at one instant leave a large derivative unconstrained.

### How dark does the correction look?

Calibrating Einstein gravity with the chosen constant G_lab gives total effective w=(1−C_L)/3. All six sampled totals decelerate since C_L<2. Removing the visible radiation gives residual density (V−1)ρ_L and residual w=[1−C_L V/(V−1)]/3 where defined. Rows one through four need **negative** residual density at this calibration. The last two give positive residual density and w near −.45, mimicking a transient negative-pressure contribution. At the tuned point the residual density vanishes while its pressure is −C_L ρ_L/3. Under a different g the residual changes, while the total w does not. In dilution C_L tends to zero and V to 1/[g(1−f)], f=e_R/(e_L+e_R). A positive excess then acts like dark radiation in the background.

No split on the regular analytic branch connected to dilution can exactly reproduce a constant-Newton Einstein mixture with nonzero dust or constant vacuum over an open interval. Indeed a_L⁴ H_L² approaches a finite constant there. A radiation plus dust plus vacuum fit gives A+B a_L+D a_L⁴. Exact equality on an open interval extends along that analytic branch to arbitrarily large a_L, forcing D=B=0. A temporary w near zero is possible, as row three shows. The other leaf still has P_R=ρ_R/3, physical sound speed squared 1/3 and a_R⁻⁴ dilution. No ratio selects the observed cold abundance or supplies cold clustering. A possible reduced propagation speed in L units needs a structure-growth calculation.

## Mass scales and direct gravity tests

Use the [fiducial rate conventions](../../LAW-0233/epochs/README.md) for a sensitivity test. H_L=4.46×10⁻¹⁶ eV at 1 MeV, 3.34×10⁻²⁹ eV near z=1090 and 1.44×10⁻³³ eV today. At the reference split the peak then needs m=4.23×10⁻¹⁵, 3.17×10⁻²⁸ or 1.36×10⁻³² eV respectively. The tuned coincidence needs 3.39×10⁻¹⁵, 2.54×10⁻²⁸ or 1.09×10⁻³² eV. Each choice puts the peak at a **different** epoch. Holding visible radiation density at the standard 1 MeV value instead multiplies each rate target by √V. This gives 2.68×10⁻¹⁵ eV for the reference split. Recombination and today require actual matter and ionization histories. These substitutions supply scales only. In particular, a late peak cannot simply be evolved to BBN on a branch with a finite high-density boundary.

* [GWTC-4.0](https://dcc-llo.ligo.org/LIGO-P2500066/public) gives a 90% single-mode bound of 1.92×10⁻²³ eV. The flat same-leaf tensor weights p, 1/2, r/2 accompany masses 0, m, m/√r. Coherent equal waveforms at small accumulated phase have weighted mass squared m². All six BBN rate targets exceed that benchmark by factors 2.7×10⁷ to 5.0×10⁸. The LS and present targets are smaller. With large phases, emission thresholds, mixing, damping or coherence loss one needs the full waveform. The single-mode statistic cannot exclude an arbitrary screened source.
* [INPOP21a](https://arxiv.org/abs/2306.07069) quotes a 99.7% Yukawa mass bound 1.01×10⁻²⁴ eV. Use its quoted mass and flag a convention issue. Its Eq. (3) uses ℏ, which gives 1.95×10¹⁴ km at this mass. Its abstract gives 1.2248×10¹⁵ km, close to using h. Even a factor 2π does not reverse the scale comparisons here. Using [the flat slow-force weights](../../LAW-0230/gravity.md), the unscreened radial force coefficient normalized at zero separation is

      F(z)=[3p+2Y(z)+2rY(z/√r)]/(4−p),   Y(z)=(1+z)exp(−z),   z=mR/(ℏc).

  Therefore F=1−[4/(4−p)]z²/2+O(z³) and the equivalent small-z mass is 1.00108 m. The LS and later peaks have small-z masses below the benchmark. For BBN targets z at 1 AU is 393 to 7226. The small-z fit does not apply. The formal force coefficient then falls to .00650 of the short-range value. Calibrating only on distant planets would absorb this constant into solar GM. It cannot absorb the discrepancy between short and distant calibrations. Finite sources and screening have to be solved.
* [Cassini](https://www.nature.com/articles/nature01997) found γ−1=(2.1±2.3)×10⁻⁵. In the small-z unscreened flat limit the temporal and spatial potentials have coefficients p+4(1−p)/3 and p+2(1−p)/3 in common units. Hence γ=(2+p)/(4−p)=.50325. This rules out using **that linear unscreened limit** at solar scales even when a Yukawa curvature or dispersion check passes. The BBN targets put the solar grazing ray at z of order unity or above, outside the constant small-z limit. The assumed screened calibration G/p requires a nonlinear solution and cannot be inferred from linear potentials.

The logs include the nominal scale Λ₃=(m² M√p)^(1/3) with M√p set to the laboratory reduced Planck mass. Background H below Λ₃ does not control microscopic thermal scattering. No stellar screening solution, multimode waveform likelihood or hot matter completion has been established. Time and distance in these comparisons come from supplied local expansion rates, temperatures, propagation distances and calibrated units. A fundamental metric giving the same records remains possible.

Run **bash replay.sh** under the pinned mpmath environment. All numerical results are model calculations. The local maximum and matrix signs are numerical checks. The force expansion, rate identities and analytic-continuation obstruction are algebraic arguments conditional on the stated hypotheses.
