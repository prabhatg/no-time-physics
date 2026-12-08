# Can a local gravity lattice pass its identities and still propagate extra waves?

**G07 · 7 December 2026.** Yes. Two local discretizations of the same linear tensor rule passed the divergence, gauge and adjoint checks. A centered spatial difference admitted seven extra static momentum zeros. The staggered difference had only the uniform zero and exactly the same free-wave dispersion as a nearest-neighbor massless matter probe. This is a conditional realization of a shared linear wave sector on a regular grid. It uses a supplied metric, tick spacing and gauge transformation.

## Frozen rule and independent readouts

G06 fixed the five-term linear operator by assuming Lorentz structure, locality and linear gauge redundancy. Here each derivative in that operator is replaced by an exchange with neighboring sites. Time spacing is 1/2 and spatial spacing is 1. Time uses a half-staggered difference in both models. Model C takes a centered spatial difference on collocated fields. Model S puts a vector component halfway along its index axis and a tensor component at the sum of its two half-index offsets modulo a whole cell; all diagonal components are centered. Derivatives map between these subgrids by a forward difference on an integer position and a backward difference on a half position. Only time is staggered in C. This specification makes the operators local without presupposing rotation symmetry of the finite grid.

The characteristic spatial derivative in a phase-aligned Fourier basis has magnitude |sin(k)| for C and |2 sin(k/2)| for S along each axis. Independent real-space tests act on unaligned stored arrays and periodic boundaries. The numerical divergence and pure-gauge responses use all ten tensor components. The inner product for adjointness uses both metric signs, both off-diagonal entries and the same grid volume everywhere. The conserved test source is the operator applied to an independent arbitrary field; this tests the off-shell identity but does not simulate a matter stress source or its backreaction.

The probe is a harmonic massless scalar, with ordinary nearest-neighbor spatial springs and a centered second time difference. The observer compares its phase frequency with a physical transverse tensor polarization. For each direction, a single spatial period along the phase coordinate suffices for the time evolution; a shift along axis j acts as a shift by mode integer m_j. Frequencies were predicted before running a 64-update recurrence. The largest difference between evolved amplitudes and the frozen tensor phase histories was 1.71×10⁻¹⁴. The scalar and S tensor reduce to the same second-difference wave recurrence by construction. No atom, electromagnetic detector or independently calibrated material clock was evolved here.

## Results

| Test | Centered C | Staggered S |
|---|---:|---:|
| Largest of four normalized real-space identity residuals | 2.84×10⁻¹⁵ | 2.75×10⁻¹⁵ |
| Static derivative zeros on a 16³ momentum grid | 8 | 1 |
| Physical polarizations per tested nonzero on-shell wavevector | 2 | 2 |
| Largest tensor–matter frequency mismatch, N=16 / 32 / 64 | 5.727% / 1.443% / 0.361% | 0 / 0 / 0 |
| Largest continuum phase-speed error, N=16 / 32 / 64 | 6.648% / 1.681% / 0.421% | 0.977% / 0.242% / 0.0603% |

The momentum integers are (1,0,0), (1,1,0) and (1,2,1). Each frequency is computed at its own lattice spacing in dimensionless wave number, with N increasing the wavelength in cell units. On the finest grid both models passed all three 1% long-wave comparisons. These measurements describe linear phase propagation. Exact common phase dispersion also gives common group dispersion for S and the chosen scalar; no common microscopic causal structure has been inferred for other probes.

At nonzero on-shell effective momentum the ten-component operator has rank four, and four independent gauge directions lie in its six-dimensional kernel. Two physical polarizations survive in the quotient. This count does not apply at exactly zero effective four-momentum, where the Fourier gauge generator itself vanishes. At zero frequency each centered spatial symbol vanishes at either 0 or π. This gives eight corners, each with nearby low-frequency modes. The staggered spatial symbol vanishes only at zero in the first Brillouin zone. Time staggering gives no extra temporal zero there. Direct differentiation of the corresponding constant or alternating real arrays confirmed zero gradient exactly. The standard staggered-wave dispersion has the same half-angle structure in simpler wave problems: [numerical wave-equation reference](https://joaobuibergen.github.io/numerical-modeling-notes/TheWaveEquation/solutionStaggeredGrid.html).

**Can a source excite the extra branch?** In a supplementary 256-plane transverse-traceless velocity kick, a single excited plane put half of the initial low-frequency kinetic energy (ω<0.25) at |k|>π/2 in C. Driving two adjacent planes equally reduced this to 0.5504%; it did not remove the branch. S had zero edge contribution in that band for either drive. The energy fractions concern a one-dimensional probe of the axial branch and the prescribed initial kick. They do not measure radiated energy from a physical point mass.

**Broken rule.** Replacing just the two wave-box terms of C with a nearest-neighbor spatial Laplacian left the operator adjoint to roundoff. The normalized divergence residual became 1.096, the gauge residual 6.765, and the source–gauge overlap 0.00875. Adjointness alone would have accepted this inconsistent hybrid. The analytic reason the consistent cases work is that their component-aligned derivative symbols commute and the same symbol occurs in all five terms.

## What was supplied

The lattice has a preferred slicing and orientation, flat Minkowski contraction, prescribed aspect ratio, unit infrared propagation speed and the gauge generator inherited from G06. No matter field selects the cell length or duration, and no mass distribution alters them. The tests concern free propagation and kinematic identities of a linear operator. Source-dependent geometry, absence of nonlinear instabilities, universality across actual clocks and the full 3+1 Einstein equations remain open.

## Reproducibility map

Check manifest.sha256 first. protocol.md and freeze.sha256 predate execution. predict.py writes predictions.csv, bound before scoring by committed.sha256. identity.py applies the local four-dimensional stencils and writes identities.csv (NumPy seed 721904). spectrum.py independently evolves the plane modes, counts ranks and enumerates static zeros in scores.csv and zeros.csv. impulse.py writes the supplementary drive-control results. All other operations are deterministic. Exact archive hashes certify archived bytes; across numerical stacks compare frequencies and residuals by tolerance before regenerating the commitment in a separate copy.

    sha256sum -c manifest.sha256
    python predict.py
    OPENBLAS_NUM_THREADS=1 python identity.py
    python spectrum.py
    python impulse.py

**Next test G08.** Deform the regular lattice while keeping continuum space flat. Distinguish a mere relabeling from a genuine change in link lengths or couplings. Freeze geometry and volume weights independently of a matter probe, then test the same discrete divergence and gauge identities against actual measured wave delays. Include a separable-coordinate control and a nonseparable shear. Identify any parallel transport or compatible connection supplied by hand. This is a prerequisite for interpreting a later source-dependent deformation as gravitational curvature.
