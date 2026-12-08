# Can a mechanical reading determine the length of a relaxed rod?
 
**Checkpoint G19 · 7 December 2026.** Twelve pairs of model rods had identical linearized equations and equilibrium lengths differing by 32.1% to 74.0%. A weak nonlinear load recovered relative length for a known homogeneous material law. Changing that law produced pairs with equal linear and quadratic responses and different lengths.
 
## A falsifiable comparison
 
A rod consists of N nearest-neighbor bonds on a line. The reader receives terminal displacement changes under small applied forces. The evaluator can independently solve for the unloaded endpoints. Distances and forces already have common modeled units, so the test asks which *unknown unloaded span* these data determine. An eight-bond specimen provides the only reference calibration.
 
Use the family U(r)=ε[(a/r)^(2p)−2(a/r)^p], with minimum at r=a. For p=6 this is the usual 12–6 Lennard–Jones potential in its minimum-distance convention. The generator writes the two power-law coefficients. The evaluator finds the zero of the bond force numerically. Its root supplies the ground-truth span. Each mobile node has unit mass, and a common time parameter defines the linear drive. The model assumes an ordered one-dimensional spatial displacement coordinate, a calibrated extension measurement and a force law. [Lennard–Jones potential and harmonic curvature, Indian Institute of Science](https://materials.iisc.ac.in/~karthik/tools/Lennard-Jones_Potential_Explorer.html)
 
Define C and Q by ΔL=C F+Q F²+O(F³). The reader estimates both using positive and negative terminal forces at three amplitudes. For a homogeneous stable chain, inversion of the bond force near the minimum gives
 
$$k=U''(a)=2p^2\epsilon/a^2,\qquad U'''(a)=-3(p+1)k/a,$$
 
$$C=N/k,\qquad Q=3(p+1)N/(2ak^2),\qquad C^2/Q=2Na/[3(p+1)].$$
 
One calibration therefore predicts the relaxed span ratio from C²/Q for homogeneous rods sharing p. Neither N nor unloaded endpoint position enters that reader. A separate harmonic drive measures complex terminal displacement at three frequencies for clamps and damping fixed across specimens.
 
## Held-out results
 
| Material change | Span estimates within 1% | What the comparison tests |
|---|---:|---|
| Homogeneous, p=6, varying stiffness and spacing | 12/12 | Transfer from the reference |
| Increase spacing and binding energy together, preserving k | 12/12 | Same linear dynamics as its base; nonlinear response changes |
| Reference material with a different number of bonds | 12/12 | Count-only control |
| Change p and spacing while preserving the first two response coefficients | 0/12 | Estimates ranged from 46.15% low to 40.00% high |
| Two equilibrium spacings within each rod, with common k and p=6 | 0/12 | Estimates were 21.97% to 22.68% low |
 
The 12 spacing-scaled rods were 1.321 to 1.740 times as long as their base partners. Paired static compliances agreed within 1.19×10⁻¹⁰ relative and the largest three-frequency transfer discrepancy was 4.83×10⁻¹³ relative. The full linear mass and stiffness operators coincide by construction, which extends their equality to every common linear drive and boundary readout of displacements relative to equilibrium. The numerical frequency check samples this exact degeneracy.
 
The nonlinear reader succeeds for all 36 fixed-shape, homogeneous specimens, with worst relative span error 2.31×10⁻⁸. For the shape change choose a′=a(p′+1)/7 with p′ in {4,8,10,12}, and choose ε′ to keep k fixed. This preserves Q as well as C. The measured Q coefficients agreed within 1.82×10⁻⁸ relative, although the true span ratio ranged from 5/7 to 13/7. For a fixed p and k with multiple spacings, the reader returns N times their harmonic mean. The relaxed span uses their sum. Every mixed case failed the frozen 1% criterion.
 
Direct root checks agreed with the closed-form span within 1.12×10⁻¹⁵ relative. The maximum force residual was 3.10×10⁻¹⁶, the largest discrepancy between extrapolations was 3.88×10⁻⁸ relative and every measured tangent stiffness was positive. All frozen numerical thresholds passed.
 
## What would distinguish the rods?
 
A ruler made from a known interaction can encode a length ratio in its response. This inference requires a stable relation between the material law and the measurement. Here even two response coefficients leave a controlled ambiguity across materials. A calibrated displacement sensor is already a spatial standard, and the equilibrium coordinate sets the evaluator's notion of length. There is no derivation of an absolute length or a source-generated spacetime in this experiment.
 
A separate formal observation extends the question beyond this potential family. In an open chain, replace each allowed bond potential Vᵢ(r) by Vᵢ(r−bᵢ), and shift each reference node j by the sum of preceding bᵢ. For corresponding initial data the forces at every displacement from equilibrium are identical. All force-driven histories of those displacements coincide and the unloaded span changes by the sum of bᵢ. This construction assumes bonds stay in their shifted domains, a fixed left endpoint, and boundary drives and readouts insensitive to absolute positions. An independent interaction sensitive to the spacing could distinguish these systems. Testing what supplies that sensitivity is the next question.
 
## Reproducibility map
 
PCG64 seed 191227 generates 12 case blocks. The archive includes the pre-score protocol and input hashes, 60 specimen results, 360 signed force–extension observations, 180 complex transfer values, 24 paired comparisons, numerical checks and runtime versions. See README.md for exact replay commands.
