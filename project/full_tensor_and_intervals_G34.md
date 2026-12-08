# G34 · Which part of the binary radiation law can be recovered, and which intervals remain undetermined?

**7 December 2026.** G33's position-only source fails on eccentric binaries. G34 let the outgoing wave carry the full, velocity-dependent Newtonian mass-quadrupole acceleration. Varying that coupling gave a leading source-reaction law and the boundary energy and angular momentum needed to balance the radiation. Up to an explicit shift in source coordinates, the reaction agrees with the leading Burke–Thorne expression on Newtonian trajectories. This is a conditional analytic result. We supplied the quadrupole source, its GR coupling, a Newtonian clock and geometry and the outgoing wave law.

A separate measurement question survives the improvement in radiation dynamics. In a controlled 1+1-dimensional class, all exterior pulse and clock records were identical for three geometries whose static proper lengths were **0.7285, 1.0000 and 1.4570**. One calibrated interior clock distinguished the three. This gives a concrete condition on what an event-based account of intervals must explain.

## The first-order reaction

Let q and v be the separation and velocity, μ the reduced mass, and use units G=c=M=1. The prescribed endpoint is
$$
K=\ddot I_N=2\mu\,\mathrm{STF}\!\left(vv^{\mathsf T}-qq^{\mathsf T}/r^3\right).
$$
STF selects the symmetric trace-free part. The five independent tensor components are mass-source components; a fixed far-field viewing direction measures two transverse polarizations. Let $T=-\lambda\dot K_N/5$ denote the traction on the source, with λ a diagnostic radiation-strength multiplier and the derivatives evaluated on the reference Newtonian flow at first order. From the work $T:\delta K$ the transpose Jacobians give
$$
p_b=K_v^{\mathsf T}:T=4\mu T v,\qquad F=K_q^{\mathsf T}:T-\dot p_b .
$$
On a fixed Kepler orbit, the outward energy equals minus the integrated mechanical work minus the change in $v\cdot p_b$. For angular momentum, the corresponding stored quantity is $q\times p_b$. The terms are total derivatives; they can cancel on a complete reference ellipse and be large over a partial orbit. The split into stored and mechanical quantities depends on the source variables and the boundary interaction.

| Test | Result |
|---|---|
| Four reference ellipses at e=0, 0.22, 0.48 and 0.65 | Energy and vector angular momentum per orbit matched the independent Peters quadrupole values within 3.71 × 10⁻¹⁴ and 3.06 × 10⁻¹⁴ relative. The imported source law implies this target. |
| Prespecified partial arc at e=0.65 | Bare mechanical energy and angular-momentum changes missed the outward transfers by 76.42% and 17.82%. Including the two derived boundary terms reduced the relative errors to 4.18 × 10⁻¹⁵ and 1.56 × 10⁻¹⁵. |
| Evolving binary at e=0.52 | At full diagnostic coupling, first-winding losses were 0.4553% and 0.3073% above predictions on the frozen initial ellipse. Extrapolation towards weak coupling using two smaller strengths left relative differences of 1.09 × 10⁻⁶ and 4.82 × 10⁻⁷. |
| Source derivative control | Dropping the time derivative of boundary momentum misses roughly half the per-cycle reaction in the tested cases. Complex-step differentiation independently checked the retained force derivatives within 7.87 × 10⁻¹⁶. |

The candidate flux was computed from the source tensor. The source loss was computed independently from work and torque on the orbit, including the boundary variations. These are synthetic first-order and weak-coupling tests. [Peters and Mathews, eccentric binary radiation](https://doi.org/10.1103/PhysRev.131.435) · [Peters, energy and angular-momentum loss](https://doi.org/10.1103/PhysRev.136.B1224).

### Why two coordinate forces can disagree

Varying the acceleration-dependent $\ddot I$ first, before reducing it on Newtonian motion, gives $F_{\rm BT}=2\mu\ddot T q$. Let $a_N$ be the Newtonian acceleration and $A=\partial a_N/\partial q$. The force from reducing the endpoint first satisfies the exact reference-trajectory identity
$$
 F_{\rm BT}-F=\mu(\ddot X-A X),\qquad X=2Tq .
$$
This follows by varying the difference between the two endpoints, which is proportional to $a-a_N$, and integrating by parts. Its implication for trajectories is a first-order coordinate and initial-data transformation. On two independently selected ellipses the raw force waveforms differed by 17.89% and 21.83%; after the shift, two solutions of the linearized orbital equations agreed to within 1.16 × 10⁻¹⁰ relative to the shift scale. Comparing at the same numerical initial coordinates without transforming the initial data failed. This result establishes equivalence at the retained order on these backgrounds. It leaves finite-coupling physics, scattering and higher post-Newtonian orders untested. [Blanchet, post-Newtonian radiation reaction](https://link.springer.com/article/10.12942/lrr-2014-2).

### Independent phase-space formulation

A second action uses canonical momentum p and couples the tensor $gK(q,p/\mu)$ to a five-component outgoing line. The Poisson brackets of the five endpoint components make a real antisymmetric matrix B. The instantaneous outgoing boundary problem has a unique solution because $I-CB$ is invertible for real C, with the coupling factors included in B. The source Hamiltonian H and canonical angular momentum $q\times p$ balance the outgoing flux of this reduced model exactly. At finite coupling the measured velocity differs from $p/\mu$. Using $\mu q\times\dot q$ alone left a 2.24% residual relative to the radiated angular momentum in the inclined e=0.60 run. Across the nonzero cases, the canonical conservation residuals were below 7.86 × 10⁻⁹ and 1.14 × 10⁻⁸ of the emitted energy and angular momentum.

The comparison held physical q and measured velocity fixed across formulations. After including the first-order boundary correction to the momentum, the relative acceleration difference scaled as λ² with exponents 2.00007 and 1.99971 on two eccentric states (λ=g²). Omitting the momentum shift gives an initial velocity difference linear in λ. Different formulations can therefore reproduce the same tested leading-order observables. Uniqueness of their continuation to stronger coupling requires further physical information.

## Off-axis detectors

Four held-out source configurations and four viewing directions gave 16 comparisons. The independent detector differentiated projected point-mass moments on its own sampling grid. The largest relative errors were 2.81 × 10⁻⁷ for strain and 4.07 × 10⁻⁶ for the transverse tidal acceleration. For the e=0.65 edge-on configuration, the old G33 angular completion missed the tidal waveform by 20.81%; using the improved in-plane components alone still missed it by 5.69%. A ring of four equal positive masses with varying radius gave a polar null and a finite edge-on signal. A favorable view cannot establish that all source components are correct. Propagation, retardation, detector axes and the weak-field response are supplied.

## A distance and clock counterexample

We asked two distinct questions. First, can the result of a given event rule be independent of the order in which a simulator evaluates ready events? In the implemented finite graph, every event has a deterministic rule on fixed predecessor values. Induction on the partial order proves uniqueness of its records. All 4,375 records agreed bit for bit under five valid topological schedules. A reflected signal first influenced the source after 48 links. The chosen graph and its local rules still fix which events are adjacent. No seconds or metres emerge from that induction.

Second, do sparse exterior records of massless pulses determine a proper length? Consider a separate classical 1+1 model with a static conformal metric $ds^2=e^{2\alpha f(x)}(-dt^2+dx^2)$, with x from 0 to 1 and $f(x)=\sin^2(2\pi x)$. At the left end, midpoint and right end f vanishes. The three supported clocks consequently see the same elapsed proper time for all α. Unparametrized null paths are unchanged, and the conformal factors cancel in the two-dimensional massless kinetic action. The chosen pulse records, including the round trip, cannot determine α. This equivalence concerns these fixed clocks and passive massless fields.

| α | Exterior round-trip interval | Static proper length of the segment | Proper duration at x=¼ for one exterior time unit |
|---|---:|---:|---:|
| −ln 2 | 2 | 0.728500 | 0.5 |
| 0 | 2 | 1.000000 | 1 |
| +ln 2 | 2 | 1.457000 | 2 |

The measured radar length remains one in all three cases. Nonzero curvature at the marked source in the two nonflat examples distinguishes their geometry from a mere coordinate change. A calibrated clock at x=¼ breaks this particular three-way degeneracy. Such a clock alone would not reconstruct an arbitrary interior metric. The counterexample allows background metrics without enforcing Einstein dynamics and concerns proper lengths on the specified static slices. It neither excludes a theory that predicts the metric from matter nor supplies that theory.

## What the next proof must establish

**G35. Can the radiation source be calculated from local exchanges of momentum and stress without supplying the binary quadrupole at the boundary?** Start with an explicit conservative matter–field model. Derive and test the identity relating the second derivative of a mass moment to the volume integral of momentum flux, including binding-field stress and finite-surface terms. Compare independent local flux measurements with an inertial mass-quadrupole diagnostic on eccentric and nonspherical extended sources. Withhold the quadrupole from the emitter and include missing-stress, spherical and boundary-size controls. Document whether the weak propagation law, G, matter coupling, time label and physical intervals are still imposed. This builds on G27's static stress ambiguity and G34's driven radiation source.

Further proof obligations are to derive a common interval operationally from independently bound matter and light, fix the scale and sign of the interaction, recover the correct number of gravity modes and nonlinear 3+1 field equations in an explicit limit, and identify discriminating empirical observations. The exact model theorems and the counterexamples here remain valid under their respective assumptions. The accumulated simulations alone cannot establish a universal law of nature.
