# Does removing the local stress trace leave the right gravitational waves?

**G05 · 7 December 2026.** A local rule that removes the four-dimensional trace of the source still predicts a spherical breathing wave. The rule failed every spherical test and fourteen of sixteen nonspherical polarization tests. Two favorable views of a shear source hid its error. The independently scored linearized Einstein control passed all twenty-four comparisons. This identifies a necessary coefficient within one family of wave responses. It does not derive that family or Einstein gravity.

## Apparatus and frozen comparison

G04 found a time-dependent exterior clock signal for a conserved spherical scalar source. G05 tests a different candidate: let each component of a symmetric tensor propagate from the source at unit speed, with local response proportional to T_lower − λ η Tr(T). The primary prescription λ=1/4 makes this source combination traceless in four dimensions. All response amplitudes share a common factor (coupling divided by distance), removed before scoring. No response was normalized separately to the GR answer. The detector measures the electric part of the linear tidal curvature, which determines relative acceleration of nearby freely falling probes in an assumed metric coupling. The GR target uses the transverse traceless spatial projection in the radiation zone. See [Carroll, Lecture Notes on General Relativity, gravitational radiation](https://www.astro.caltech.edu/~george/ay21/readings/carroll-gr-textbook.pdf).

The source is a prescribed smooth stress perturbation about flat spacetime. For a constant symmetric matrix Q, spatial bump b=(1−r²)^4 inside r=1 (zero outside) and f=cos(ωt), take contravariant T00=(Q:Hess b)f, T0i=−(Q grad b)_i f′, Tij=Qij b f″. Partial derivatives commute, so both energy and momentum continuity hold pointwise. The function and derivatives needed at the boundary join without singular sheets. The mass perturbation integrates to zero. Q=I generates a spherical perturbation. The other two Q matrices are a rotated trace-free diagonal deformation and a rotated shear. This signed perturbation is not a complete material equation of state. Its stress, support and time dependence are prescribed; it supplies no dynamical energy ledger or radiation reaction. G04 treated reaction in a different scalar model.

Integrating the retarded kernel at leading order in inverse observer distance gives a spatial Fourier integral on the null cone. The source form factor is evaluated at its actual size and frequency, without a long-wavelength expansion. We use four directions, two finite frequencies and exactly the held-out rotations specified in protocol.md. The independent scorer computes the target from a one-dimensional radial integral and a transverse projector. No TT projection was applied to candidate outputs before scoring. Both the background Minkowski structure and the candidate's identification of tensor amplitude with a metric perturbation are inputs. Equal tidal response for different test masses is assumed. The source radius, reference phase and coupling set the scales; no physical interval scale emerges here.

| Retarded response | Spherical null, /8 | Quadrupole tidal tensor, /16 | Largest quadrupole error |
|---|---:|---:|---:|
| Primary, remove four-dimensional trace (λ=1/4) | 0 | 2 | 37.46% |
| Raw stress (λ=0) | 0 | 2 | 74.92% |
| Suppress every mode | 8 | 0 | 100% |
| Linearized Einstein trace reversal (λ=1/2) | 8 | 16 | <5.4×10⁻¹²% |
| Einstein coefficient with momentum density removed | 0 | 0 | 345.44% |

The sphere tolerance is 10⁻⁸ of the finite-frequency stress scale; the quadrupole tolerance is 1% of the full benchmark tensor norm. Direction and frequency rows reuse the same three source shapes. These counts measure coverage, not statistical confidence.

## What the tidal detector resolves

Let n be the line of sight, P=I−nnᵀ and S the spatial stress Fourier amplitude. With metric signature (−,+,+,+), conservation fixes the on-shell time components. Substituting the retarded response into the linear Riemann tensor gives

    2 R₀ᵢ₀ⱼ / ω² = (P S P)ᵢⱼ − λ Pᵢⱼ tr(P S).

The first term contains both shear and isotropic transverse stretching. The plane has two transverse directions; cancellation of the latter requires λ=1/2 for arbitrary S. For a sphere S=sI, the residual at λ=1/4 is sP/2. Its Frobenius norm is |s|/√2, in agreement with the independently integrated value 0.707107 times the stress scale. The plane breathing response changes all transverse separations in phase. Measuring plus and cross alone would miss it: adding a multiple of P leaves those two shear amplitudes unchanged. In the passing shear-source direction n=(0,0,1), tr(P S)=0, so both the raw and trace-subtracted rules pass at both frequencies. Changing viewing direction exposes the error. A zero signal also passes every sphere test, which explains the need for a nonzero quadrupole control.

The λ=1/2 calculation is a positive benchmark with its GR trace reversal supplied in advance. The uniqueness above holds only for the frozen algebraic family with conserved stress, a common massless retarded propagator and the same metric probe response. Gauge terms can change the potential without changing tidal curvature. Near-zone fields, nonlinear self-coupling and alternative propagators cannot be identified by this far-zone test.

## Numerical and formal checks

The independent three-dimensional volume integral gave a maximum scaled conservation residual of 3.40×10⁻¹⁴ at high resolution. An added pure-gauge polarization gave a maximum absolute tidal residual of 1.68×10⁻¹⁶. Rotating detector axes by 0.31 radians mixed plus and cross by twice that angle to within 2.07×10⁻¹⁶ of the source scale for the GR control. The radial form-factor comparison differed by at most 7.31×10⁻¹⁵ in normalized stress norm. Increasing quadrature order from 10 to 18 changed any stored tidal component by at most 4.14×10⁻¹⁴ in raw normalized-coupling units. Deleting the momentum density breaks conservation and produces spurious longitudinal tides.

A supplementary direct phase measurement used screens at 100 and 100.63 source radii in the leading far-field kernel. At ω=.7 and 1.6 the respective phases advanced by .441 and 1.008 radian, yielding unit speed to within 8×10⁻¹⁵. This verifies implementation of an assumed retarded phase. It neither detects an independently emergent light cone nor verifies a finite-distance wavefront or interior dynamics.

## Reproducibility map

Run from the extracted directory with Python, NumPy and SciPy (versions.txt). No seeds or fitted parameters were used. The package preserves protocol.md, its pre-run hash, all quadrature predictions at both resolutions, and the pre-score commitment. predictions.npz stores source matrices, directions, complex integrated stresses and candidate tidal tensors. The last axis pair indexes spatial directions, with model order four-trace, raw, silent, Einstein, missing current. scores.csv stores the full independent diagnostic and polarization amplitudes. phase.csv records the screen comparison. Verify the archived hashes first. On another numerical stack compare arrays before regenerating a local byte commitment in a separate copy.

    sha256sum -c manifest.sha256
    OPENBLAS_NUM_THREADS=1 python predict.py
    OPENBLAS_NUM_THREADS=1 python score.py
    OPENBLAS_NUM_THREADS=1 python propagation.py

**Next unresolved question G06.** Can local consistency of a symmetric exchange field enforce the successful coefficient before comparison with radiation data? Start with the general Lorentz-invariant linear second-derivative operator for a symmetric rank-two perturbation. Test the divergence identity, coupling to conserved sources, gauge redundancy, surviving degeneracies and independence from variable redefinitions. Compare static exchange between massive sources with the radiative tidal result under one normalization. State explicitly whether locality, Lorentz invariance, gauge redundancy and universal coupling have been postulated. Full nonlinear 3+1 Einstein dynamics and emergence of an interval reference remain open.
