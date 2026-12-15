# Same measured local work for a larger range of N

[Follow-up design](electric.md)

Extend the [LAW-0191 calibration](../LAW-0191/electric.md) to N≤64 and try 128. Use independence of all three temporal orientations jointly in axial gauge. Check the sharper diagonal bound with two sums. Use that same bound also to tighten the radial replacement cost δ. This is a follow-up after the first table. Keep both. No inference about the long-distance force.

## Endpoint calculation

**Certified scalar margins, analytical ensemble reduction.** Use V=L⁴ matter sites, F=6(2L)²(2L+1)² fine plaquettes and E=4(2L)(2L+1)³ links as in the parent. Then E≤F and F≥96V. The [meter checker](meter.py) bounds the massless diagonal by .903. It computes the central probabilities both by the trinomial formula and the ratio recurrence of [LAW-0192](../LAW-0192/edge/README.md), checks the induction by Z3, and adds (2/3)Σ_{j>100}1/(4j²)≤1/600. This sharpens δ to .903m² and the site correction to 3.612m². A first trial of log(1.51·.903)<.31 failed. The checker accepts .312. Hadamard on the two inverses gives the log spread of the integrated matter weight at most 2NV·.312 <40V for N≤64.

Normalize the mean temporal plaquette μ over all three orientations. At zero Wilson coefficient, entropy relative to Haar is at most 40V. The F/2 temporal plaquettes are jointly independent under Haar on an open box. Fix every temporal link to one on its disjoint time tree. Conditional on those old links the transformed spatial links remain independent Haar. For each spatial bond the initial link and successive temporal differences are independent Haar by a triangular transformation. Each square then has log generating function bounded by t²/4 by the cosine series. Testing entropy at t=2μ yields at least F μ²/2 ≥48Vμ². Thus μ<15/16. The same budget does not establish this at N=128.

Let X sum all plaquette cosines and b=Nβ₀. Axis symmetry identifies μ with E[X]/F, and its derivative Var(X)/F is positive by full support. For b=256 restrict every link to ±1/32 radians. The log probability penalty is less than 5E, and every plaquette costs at most 1/128. The pressure secant implies 256(1−μ)≤2+5+40/96<8. Both 15/16 and 31/32 have a unique finite-box calibration. The bound on C holds uniformly along either matched sequence. Assuming a homogeneous limiting state that retains the measured mean is necessary for the joint interpretation.

The meter includes perimeter effects. A propagating transverse pole, the static work over large separations, charge screening and a line of constant renormalized physics remain unresolved.
