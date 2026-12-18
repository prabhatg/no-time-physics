# Can ordinary fields integrate an entire causal past?

**Exactly in de Sitter, with a sharp restriction on the geometry.** On flat spatial slices with time-varying H, no finite set of canonical Klein–Gordon fields with fixed linear injection and readout realizes a nonzero constant retarded response over the whole interior of every causal past. This holds even for a general smooth, time-dependent mass matrix. It concerns field response. Vacuum stress requires a separate calculation.

[Frozen claim](plan.md) · [Lean algebra](Front.lean) · [Axioms](Front.log) · [Checks](check.py) · [Results](check.log)

## Assumptions and normalization

Use four dimensions, a prescribed metric a²(−dt²+d**x**²), expanding or contracting on a smooth conformal-time interval with a>0, no spatial identifications, and zero incoming fields. Denote source and detector conformal times by s<t, r their comoving separation, and H=a′/a². The input is a unit scalar impulse per proper four-volume. Define the retarded Green matrix by (−□+M²)G=Iδ⁴/√−g, where the real scalar multiplet has canonical kinetic terms and no first derivative mixing. A constant bare mass matrix plus a constant curvature coupling matrix times R=6a″/a³ is included. Let p and q be fixed injection and observation vectors, respectively. Require qᵀGp=C Θ(t−s−r), C nonzero with mass dimension two.

Conformal rescaling g=a(t)a(s)G gives a unit coordinate delta source for

    ∂t²−∇²+U(t),    U=a²M²−(a″/a)I.
    4πg = Iδ(t−s−r)/r + F(t,s,r) Θ(t−s−r).

A direct delta disappears iff qᵀp=0. Equating the remaining delta coefficient along the front gives 2 d[rF(s+r,s,r)]/dr = −U(s+r). The lower endpoint vanishes by regularity. Thus the smooth part at the inner edge of the cone is exactly

    qᵀ G p |edge = −∫ₛᵗ a(u)² qᵀM²(u)p du / [8π(t−s)a(t)a(s)].

This derivation uses just the first transport equation. No simultaneous diagonalization or commutation at distinct times is required.

## Classification

1. Sending t to s gives −qᵀM²(s)p=8πC everywhere. Hence the exact target requires ∫ₛᵗ a²du=(t−s)a(t)a(s). Differentiating in t gives 1/a(s)=1/a(t)−(s−t)a′(t)/a(t)². Thus 1/a is affine, equivalently H constant. Even a smooth gain at the detector alone cannot repair a varying H. The unamplified edge expression, extended across the diagonal, is smooth and symmetric. If it depends only on t for s<t, its s derivative vanishes there and at coincidence. Symmetry forces the t derivative to vanish at coincidence too. The diagonal value must be constant.
2. Suppose now that masses and curvature couplings are constant. Since R is constant the effective mass matrix is a fixed symmetric matrix. Diagonalize it and combine repeated eigenvalues using weights qᵀPᵢp, Pᵢ the spectral projectors. In the open interior each tail is an eigenfunction of □ with its own eigenvalue μᵢ (effective mass squared). Nonzero tails at distinct eigenvalues are independent, by applying products of the operators □−μⱼ. The target constant has eigenvalue zero. Any nonzero-mass contribution with nonzero net weight must therefore have zero tail. The individual edge coefficient is (2H²−μᵢ)/(8π), so only μᵢ=2H² is tail-free. At H=0 the massless field itself has zero tail, excluding the target. For nonzero H, the only possible net weights are equal and opposite on 0 and 2H².
3. Sufficiency follows from the explicit pair. Write a=−1/(Ht) after translating the time origin. The effective μ=2H² mode has U=0. The massless mode has U=−2/t² and F=1/(st), which solves the interior and front equations. Hence

       G₀−G₂ = H² Θ(t−s−r)/(4π),
       p=(1,1)/√2, q=(1,−1)/√2  ⇒  qᵀGp=H² Θ(t−s−r)/(8π).

   The code also checks the spatial Fourier transform using the ball integral [sin(kd)−kd cos(kd)]/k³, d=t−s, and both initial data. The fields have positive kinetic energy. The negative weight arises in a cross measurement. An autocorrelation with p=q retains a direct delta for every nonzero real p. Equality of a curvature-coupled propagator and a constant-mass propagator on this background does not imply equality of their metric variations.

## How far off is a time-dependent background?

Define Rₐ=avg_[s,t] a²/[a(s)a(t)]. Coincident calibration fixes the edge response at any other pair to C Rₐ. Its short separation expansion is 1−a²Ḣ(t−s)²/6+O((t−s)³) relative to target, with the dot denoting cosmic time at the source. Even approximate tuning has a price. If the uniform relative error is at most ε, then after normalizing by C all diagonal values lie in [1−ε,1+ε]. The finite edge belongs to Rₐ times this interval and must also belong to the first interval. Necessarily ε≥|Rₐ−1|/(Rₐ+1).

| Prescribed a | (s,t) | Edge ratio after exact calibration | Uniform error floor |
|---|---|---:|---:|
| Radiation, t | (1,2) | 7/6 | 1/13 |
| Dust, t² | (1,2) | 31/20 | 11/51 |
| Expanding de Sitter, −1/(Ht) | (−2,−1) | 1 | 0 |

These floors are necessary conditions. They concern the smooth signal immediately inside the wavefront. A finite detector bandwidth or a single fixed source time defines a weaker problem. The experiment would compare a known impulse to zero source and compare the same calibrated detector gain across several endpoints. Establishing the front requires propagation, synchronization, spatial positioning and amplitude standards. No observational sensitivity or emergence of those standards follows.

## Stronger rivals and prior work

On dust with a∝t², minimal and conformally coupled massless modes have the same two reduced potentials −2/t² and 0. Their difference gives Θ/[4π a(t)t a(s)s]. Selecting a source gain a(s)s/L and a receiver gain a(t)t/L restores a constant Θ/(4π L²). The price is an external length L and two endpoint calibrations dependent on age. This changes the signed impulse strength relative to a fixed local action mark. A different route on arbitrary flat FLRW uses the conformally covariant fourth-order Paneitz operator, reducing to a⁻⁴(∂t²−∇²)². Its retarded kernel with invariant source is Θ/(8π). Treating this as a prescribed integral with retarded data does not establish a healthy local quantum fourth-order degree of freedom.

The de Sitter tail is established in [Chu, arXiv:1305.6933](https://arxiv.org/abs/1305.6933), with FLRW power-law kernels in [Chu, arXiv:1504.06337](https://arxiv.org/abs/1504.06337). The causal volume and fourth-order operator appear in [Park and Woodard, arXiv:0910.4756](https://arxiv.org/abs/0910.4756). The de Sitter propagator subtraction also appears in a different quantum setting in [Myung and Moon, arXiv:1412.7263, Eq. 24](https://arxiv.org/pdf/1412.7263#page=6). The contribution tested here is the fixed-probe classification, quantitative error floor and gain counterexample. No priority claim is made.

The operator, distributional transport, coincidence argument and spectral classification are analytic. Lean checks the tangent identity, the lower bound for Rₐ≥1, the derivative equality and the normalization step. SymPy checks the PDE identities and ratios. Three Z3 exclusions and two witnesses check finite subclaims. Run bash replay.sh with the parent environment.
