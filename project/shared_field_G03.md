# Can a shared electric interaction predict clock, ruler and light responses?

**G03 · 7 December 2026.** A local electric-loading rule used the same capacitance for Coulomb binding and for transverse waves. It predicted approximately twice the weak gravitational clock shift, expansion of the bound ruler and one quarter of the GR light deflection. Those three failures persist under grid refinement. A change to magnetic response alone restores the leading bending coefficient while leaving both material failures intact.

## Source, physical scales and bench apparatus

As in G01 the prescribed mass distribution generates U by integrating enclosed mass divided by squared radius outward to infinity. A=exp(−U), with G=c=1 and the clock at infinity fixing normalization. A ball of radius 1.5 and a shell of the same radius gave identical U at r=2,4,8 for all masses. At M=.006 the central ball potential was .006 and the shell value was .004. This checks the source solver against the analytic sphere and shell solutions. The source is held fixed. Its stress, energy exchange, retardation and the energy of the test devices do not feed back. Euclidean flux areas and the background grid are given.

Two opposite charges bind by a radial electric field. Across a spherical radial cell [x,y] unit outward displacement flux gives potential drop (1/x−1/y)/C after fixing the Coulomb normalization. A finite-difference reduced radial Hamiltonian uses this integrated potential and kinetic hopping T/(2mh²). Its first s-wave gap sets the tick, and ground-state RMS separation sets the ruler. Bare reduced masses 1 and 1.5 model two specimens with the same charge. The atomic length and energy scales depend on these masses, charge, hopping and ℏ=1. Each local specimen occupies a patch small compared with the source gradient. Bond sizes are in microscopic units, distinct from macroscopic source radii.

The transverse sector is a periodic lossless LC line using the same electric coefficient C, with neighboring flux coordinates coupled by inverse inductance 1/L. We start a sinusoidal flux displacement with zero current-like velocity and record its first amplitude zero. This measures one quarter of its oscillation period and hence the phase speed at fixed wave number. The flat reference uses the same grid and step. We measure stationary normal modes, not single-photon emission or a pulse arrival through the entire gravity field. The construction assumes link spacing, a common update reference, continuous phase dynamics and separation of scales. This is an effective electrostatic and electromagnetic transmission-line model. It supplies no microscopic justification for a common reference step without fundamental time.

## Frozen predictions and independent checks

Write C=A^e, L=A^l, T=A^t. In a homogeneous patch the Coulomb problem gives gap ∝ 1/(T C²) and radius ∝ TC. The LC dispersion gives index ∝ sqrt(LC). Thus the clock exponent is −t−2e, ruler exponent is t+e and the index exponent is (e+l)/2. These follow from binding and propagation equations separately. At leading order the asymptotic bending coefficient bα/M equals −(e+l), from the transverse gradient of log(index). The comparison uses weak isotropic GR exponents 1,1 and bending coefficient 4. The metric is used only for scoring. The field law A and geometric background are explicit imported assumptions.

| Constitutive rule (e,l,t) | Predicted clock exponent | Ruler exponent | Leading bending coefficient | Passes, clock / ruler / bending |
|---|---:|---:|---:|---|
| Electric loading (−1,0,0) | 2 | −1 | 1 | 0 / 0 / 0 |
| No response (0,0,0) | 0 | 0 | 0 | 0 / 0 / 0 |
| Change magnetic coefficient (−1,−3,0) | 2 | −1 | 4 | 0 / 0 / 18 |
| Engineered joint law (−2,−2,3) | 1 | 1 | 4 | 18 / 18 / 18 |
| Change heavy specimen's hopping exponent to 2 in joint law | 1 or 2 | 1 or 0 | 4 | 9 / 9 / 18 |

The common denominator per column is two specimens × three masses × three radii. Optical values repeat across the two specimen masses and sample the same power law across patches. The two impact parameters give the same leading coefficient. Neither replication represents independent statistical trials. Supported clock comparisons follow by dividing the two gap readings. For instance the primary outer/inner ratio at r=4 and 2 is exp(M/2) in the continuum, versus the leading GR shift M/4 from unity. G01 tested free fall; no new test-body motion was simulated here.

The successful control solves three algebraic constraints: imposing unit clock and ruler exponents fixes e=−2 and t=3, and imposing bending 4 fixes l=−2. These parameters were specified as a positive control before calculation. The numerical agreement does not derive these constitutive laws. A candidate microscopic mechanism must explain why the electric and magnetic coefficients change together and why matter hopping follows the third power for different bound systems.

## Numerical verification and further discriminator

At fine resolution, primary clock exponents were 1.999438–1.999752, ruler exponents −0.999867 to −0.999700, and bending coefficients 1.000008–1.000022. The largest observed fractional energy excursion over a quarter oscillation was 9.64×10⁻⁵ or less across both grids. For the engineered control, halving the spatial mesh and doubling the wave-chain length reduced maximum errors in the three response coefficients from (.00226,.00121,.000311) to (.000566,.000302,.0000763). A combined refinement is reported; it does not isolate the temporal discretization error.

As a supplemental check we traced rays through the varying constitutive index using the full planar eikonal equation. These trajectories use asymptotic endpoints approximated at ±1000b. The primary finite-mass coefficients were 1.00031–1.00316; the joint control gave 4.00503–4.05102. The leading comparison uses the frozen first-order scorer. A separate normal-incidence interface check distinguishes the two laws with identical index: a discontinuity from A=1 to .8 reflects 1.23457% of incident energy under magnetic-only adjustment, versus zero under the joint law. Continuity of voltage and current fixes the amplitudes, and reflected and transmitted flux sum to unity. This step is a constitutive stress control, not a spherical gravitational source or an astrophysical forecast.

## Reproducibility map

Check manifest.sha256 in the extracted directory. protocol.md and freeze.sha256 precede generation. predict.py generates source.csv (20 rows) and predictions.csv (180 rows). committed.sha256 binds both before scoring. score.py verifies this commitment, checks source profiles, and generates scores.csv and ray_integration.csv. interface.py produces the supplemental interface.csv. All cases are deterministic. Python 3, NumPy and SciPy suffice. To reproduce on the archived toolchain run the commands below. If a different numerical stack changes digest bytes, compare predictions numerically in a separate copy before explicitly regenerating the local commitment.

    sha256sum -c manifest.sha256
    python predict.py
    python score.py
    python interface.py

**Next unresolved question.** Can the same exchange rule conserve total source-plus-field energy and transfer a moving source's influence at finite speed? Freeze a conserved redistribution of the same mass, measure causal arrival, static limit and residual radiation, and compare against a scalar-wave control and the GR vacuum exterior for spherical motion. This would distinguish scalar monopole radiation from tensor gravity before investing in any engineered response coefficients. Dynamic interval generation, universality of free fall and the 3+1 Einstein field equations remain open.

Background: C. M. Will, The Confrontation between General Relativity and Experiment, §4.1.1, https://doi.org/10.12942/lrr-2014-4 . Lossless Maxwell-medium propagation and impedance: https://ws.engr.illinois.edu/sitemanager/getfile.asp?id=162 .
