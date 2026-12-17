# A dark single-phonon line can coexist with a pair continuum

[Initial design](design.md) · [Extension](extension.md) · [Code](pair.py) · [Log](pair.log) · [Lean](Pair.lean) · [Prior normalization](../../LAW-0242/spectrum.md)

**In the harmonic model, every massive internal oscillator has a pair transition even when the linear bulk drive cancels.** Its narrow-band yield is very small. An anharmonic rival can suppress that same transition while preserving the entire infinitesimal dispersion. The rival is a leading-order counterexample, not an all-orders cancellation.

I received the parent's linear selection question and previous normalization. This is an independent calculation. For related work on two-phonon production and contact versus anharmonic contributions see [Campbell-Deem et al.](https://arxiv.org/abs/1911.03482). Their dark matter scattering operator differs from the conserved trace absorption used here. No claim of priority.

## What couples to a uniform drive?

Use the parent nonrelativistic, globally conserved body and remove translation. Frequencies are energies with ℏ=1. In each real mass-normalized normal coordinate Q of frequency ω let x be the projected equilibrium position. For a harmonic potential in Cartesian displacements the integrated spatial stress trace is

    Θ = Σ [P² − ω²Q² − ω² x Q].

The temporal integral of the energy density is diagonal at zero spatial momentum. The quadratic term is −ω(a²+a†²). Its ground-to-two matrix element is −√2 ω. The kinetic and bond terms have the **same** sign in this matrix element. Dropping either term reduces the rate fourfold. By the parent definition b=2|Θ_n|²/Ω_n, the final state has energy Ω₂=2ω and b₂=2ω. Its inverse moment 1/(2ω) is the zero-point part of the inertia. The linear term gives b₁=ω²x² at Ω₁=ω. Orthogonal final states add in the inclusive spectral sum. In this harmonic model B is the affine stiffness plus Σ2ω, and the inertia is its equilibrium value plus Σ1/(2ω). Do not add this pair weight again if the measured budget already includes quantum fluctuations.

On a periodic chain the two real modes of generic ±q combine to give one opposite-momentum pair with matrix element −2ω. The summed strength is still that of two real oscillators. Zero modes are removed and isolated self-inverse momenta count once. A uniform stretch shifts all identical bonds equally, so the linear force cancels at every interior site. For free ends the affine term lives at the boundaries. The tests for 8, 33 and 128 free sites find the linear source only at the end layers and recover both sum rules. At 128 sites of the three-bond example the pair inertia is 1.37×10⁻⁶ of the equilibrium inertia. Linear boundary and pair weights cannot be treated as two copies of the same budget. The periodic model computes a bulk limit, not the surface response of a finite sample.

## Longitudinal calibration and holdout

Adopt the [silicon acoustic speeds and frequencies](https://www-f9.ijs.si/~matevz/silikon/Semicond/Si/mechanic.html) and [structural data](https://www-f9.ijs.si/~matevz/silikon/Semicond/Si/basic.html). Use a chain surrogate for successive [100] planes spaced by d=5.431 Å/4. Treat all sites as independent chains transverse to the axis and allocate one coordinate per atom. This makes the one-dimensional density of states explicit and does not reconstruct the silicon dynamical matrix. The harmonic dispersion is

    ω(q)² = 4 Σ_r κ_r sin²(rq/2),       0 ≤ q ≤ π.

Here q is the dimensionless phase per plane and κ_r is spring constant divided by atomic mass in energy units. Fit Σ r²κ_r=(ℏv_L/d)² with v_L=8430 m/s, and ω(π/2)=2πℏ×12.3 THz for X. Folding the chain at X gives the optical comparison at q=π. With two bonds the folded frequency is **14.6484 THz**, 5.49% below 15.5 THz. This fails the preset 5% retrospective test. Adding a third bond fits this known frequency, giving κ=(.00101357,.000133260,.0000137232) eV². Subsequent agreement there is imposed. No measured transverse dispersion or low-temperature correction is encoded.

## Counts and linewidth

Use N=2.147×10²⁵ sites/kg from the reference density and atomic concentration. Assume ground-state preparation and an incoherent stationary halo with number density n=.4 GeV/cm³ divided by m=.020 eV. The incident kinetic energy is uniform on [W,2W] with W=10⁻⁸ eV. Per site integrate the pair strength b=E(q)=2ω(q) over the allowed set with measure dq/π. Multiply the integral by πNn/(12M²W) and one year in inverse eV. The differential center estimate agrees with the integral at relative tolerance 10⁻⁶. The following results are synthetic ideal primary yields before detection losses.

| Longitudinal model | B₂ per site (eV) | B₂/B_affine | Fraction of B₂ in band | Primary events per kg year |
|---|---:|---:|---:|---:|
| Two bonds | .08666 | .00419 | 9.15×10⁻⁹ | 5.54×10⁻¹³ |
| Three bonds | .08842 | .00428 | 8.98×10⁻⁹ | 5.55×10⁻¹³ |

The 20.66 eV affine budget per site would give .0144 events/kg year if ideally concentrated. Even moving the whole three-bond **pair** area into the band would give only 6.18×10⁻⁵. A toy flat internal branch of one 10 meV oscillator per site tuned precisely to the halo center gives 1.40×10⁻⁵ at harmonic strength. All miss the one-event target. The numbers count each conversion once even when both phonons are measured. For recognition η and no backgrounds the expected registered number is η times the primary mean. At most this many per kg year are expected to give a retained record. There is no measured η or guaranteed register lifetime. A full noise model requires loss, thermal creation and readout dynamics. Energy deposition alone does not read a phase.

A grid of identical periodic chains with exactly sharp lines and zero incident axial momentum has distinct phase spacing 2π/N_chain. The selected interval in q has width 1.25×10⁻⁷. The grids tested up to 10⁷ sites have no line there, while 10⁸ has two. The reported log scale πd/Δq≈3.42 mm is the length for one spacing of **free-end** standing-wave modes, twice that for one periodic spacing. Broadening or a size distribution changes these results. Grouping many identical detectors does not fill a frequency gap.

**Exploratory 3D control.** For an ideal Cartesian harmonic network, replace the dispersion by an isotropic Debye density 3E²/E_max³ per branch per atom with E_max=2ℏv(6π²n_atom)^(1/3). Use one longitudinal and two transverse branches, the latter at 5840 m/s. The pair rate is 2.91×10⁻¹³ events/kg year. Extrapolating a sound speed to the zone edge and using independent Cartesian springs are strong assumptions. Bond geometry, nonlinear strain and microscopic terms can change the pair vertex even at fixed velocity. These two approximations do not bracket real silicon.

## Finite momentum and anharmonic attack

For a purely axial harmonic chain let P be the deposited phase per site, and the created pair have phases q,P−q with frequencies ω₁,ω₂. The line-integrated bond stress has a bond factor −V′∫exp(−ikx)dx between the displaced endpoints. Expanding its integration limits to first order and V′ to first order gives the pair term. For each bond the displacement difference of one phonon multiplies the conjugate difference of the same phase after momentum conservation. Summing both assignments yields (ω₁²+ω₂²)/(2√(ω₁ω₂)). The kinetic term contributes √(ω₁ω₂) with the same sign. Thus the magnitude is (ω₁+ω₂)²/(2√(ω₁ω₂)) to quadratic order. The 1D Fourier conservation factor for the full trace is 1−(k_parallel/E)². For long chains and no transverse stress this changes the **differential continuum** center rate at parallel incidence to .999997 of perpendicular incidence including the Jacobian. The test sums the Fourier differences and solves energy conservation independently. This limit treats a wide smooth momentum density of states. It does not ensure the same discrete resonance or finite surface response. Recoil and finite transverse extent are ignored in the bulk limit.

For each bond at equilibrium length a_r=rd take physical extension u and potential

    V_r(u)=k_r[u²/2 + h u³/(6a_r) + h² u⁴/(24a_r²)].

The second derivative is everywhere positive and the unstrained Hessian is independent of h. Under infinitesimal conformal modulation, physical extension changes by f(a_r+u). The quadratic part of (a_r+u)V′ therefore has coefficient k_r(1+h/2) instead of k_r. With the unchanged kinetic part the pair amplitude in the periodic bulk is multiplied by **1+h/4**. The periodic linear term telescopes, so mixing via an intermediate single phonon at zero momentum does not restore it. For h=−2 the rate is quartered. For h=−4 this leading amplitude vanishes. This compares leading small-fluctuation vertices, retaining the order-one change from a_rV''' while omitting higher powers of displacement divided by a_r. It does not preserve loop-corrected spectra. A measured derivative of the force matrix under fractional dilation at fixed q probes h. Finite q, thermal expansion, quantum corrections, electronics and other modes need their own controls.

A **finite free dimer** invalidates the naive bulk cancellation. The cubic interaction mixes eigenstates and the linear term −ω²xQ feeds the same final pair. First-order Schrödinger perturbation of both bra and ket adds h/12 relative to the harmonic result. Equivalently the driven bond strain at 2ω has a factor 4/3 from the dimer's own motion. The leading result becomes 1+h/3. The oscillator matrices in the code include every state reachable by these terms at first order. The direct and mixing pieces are amplitudes and must be added before squaring.

## Verification and scope

[Lean](Pair.lean) checks seven algebraic implications, including normalization, positivity and the fit identities. Z3 checks four inconsistent systems and two witnesses. The operator derivation and physical model are analytical. Matrix and rate calculations are numerical. Run `bash replay.sh` or `bash replay.sh --skip-lean` under the parent dependencies.

The branch takes a Hamiltonian, spectra, metric lengths and an illumination bandwidth as inputs. Counts order the output but supply neither the duration nor spatial scale. A metric theory with the same sampling is allowed.
