# LAW-0197 · Can the measured vertex be crossed without changing the current?

**Certified obstruction.** The [crossed face current](crossing.md) has a charged-pair creation term. Keeping the normal current of LAW-0196 unchanged while inserting this term fails a finite-transfer check of the common Gaussian source. At W=8, physical momenta 0→2, the face scattering density is 1.0813824 instead of unity. No single multiplier depending only on spatial transfer fixes all tested rays. This conclusion uses the stated coarse-link interpolation.

**Certified local rivals.** Matching the determinant Hessian, the stable repeats, the delayed mixed probe and the old fourth derivative still permits a 48.9% decrease of a selected particle–antiparticle exchange amplitude. A symmetry restriction excludes the first rival. A second, rotation-symmetric contact matches even every linear current and separates at fourth order in a different direction. These statements concern calibrated external responses. Neither is a bound-state shift.

[Design](plan.md) · [Mirror control](mirror.md) · [Force control](background.md) · [B's crossing test](cross.md) · [Lean](Contact.lean) · [SMT](guard.py) · [Replay](replay.sh)

## Nonlinear current, seagull and stress

Carry over [LAW-0195](../../LAW-0195/vertex/README.md) and [LAW-0196](../../LAW-0196/vertex/README.md). A k-face average B takes the 2ᵏk! signed shortest paths from a face center to its corners. Each transports the corner field with exp(i I), I the oriented sum of fine-link angles. The inverse charged covariance in four dimensions is

    H(A) = d₀ I − Σ_S c_S B_S† B_S,
    d₀=m²+3/2,  m=sinh(π/W),  c_S=3·2^|S|/162 .

For any smooth gauge-equivariant connection map and ordered pair of paths let θ be the difference of the two resulting phases. In the hopping contribution −w exp(iθ) with positive w, the current J_X and contact C_XY multiply this contribution respectively by

    i θ_X,       i θ_XY − θ_X θ_Y .

For the improved connections below, D(A)=δ sin(dA) uses spatial fine curl d and adjoint δ. Its derivatives are δ[cos(dA)dX] and −δ[sin(dA)dX dY]. Apply the same linear multipliers as in the connection to these derivatives. Thus θ_XY need not vanish on a background. Both charge signs occur by conjugation. For G=H⁻¹ the matter determinant curvature is Tr(G C_XY − G J_X G J_Y) and the inverse response is

    G J_X G J_Y G + G J_Y G J_X G − G C_XY G.

**Proved algebra.** For a gradient Y, path differences telescope and J_Y=[H,k], C_XY=[J_X,k], k the diagonal imaginary gauge generator. Lean proves the ordered inverse response reduces to [k,G J_X G] using the stated associative and additive identities. The determinant variation cancels by cyclicity. The independent [crossing test](crossing.md) keeps both temporal sheets in the single source itself. These two inverse-response orderings and the charged antiparticle branch play distinct roles.

For a covariant central difference Dν formed by half the difference of forward and inverse coarse transports, let F be a local real diagonal displacement. Vary φ by F Dν φ and its conjugate by −φ† Dν F. The action variation has matrix

    H F Dν − Dν F H = [H,F]Dν − [Dν,F]H + F[H,Dν] .

**Proved** by Lean at arbitrary source. Each commutator with F is a finite difference of its endpoints times a transport. The first two terms give the divergence pairing and the last the external force. The sum vanishes between solutions of the two homogeneous matter equations. Variation with respect to the source requires differentiating Dν as well as H. Omitting the force in a nonuniform source generally violates balance. At zero field one free stress solution is Tⱼν=(s+t)Γⱼ/2−δⱼν cos((pν+rν)/2)cos(qν/4)(H(r)+H(p)), with s=sin pν, t=sin rν and Qⱼ=2 sin(qⱼ/4). The divergence sH(r)−tH(p) follows from Q·Γ=H(r)−H(p) and the sine difference. Lean checks the product algebra. The formula continues to the crossed sheet. This is source balance, without a dynamical field stress, a symmetric interacting stress tensor or Poincaré closure.

**Certified deletion controls.** Use two active axes on a periodic 3×3 lattice, k-face coefficients 3·2ᵏ/18 from the spectator reduction, m²=1. Turn just the first horizontal fine step at the origin by phase i. Insert X on the next step, take F supported on the origin, k=iF and the x difference. [Symbolic face averages](source.py) and an [independent rational path-pair check](verify.py) agree. Omitting either matrix ordering of the inverse derivative or its contact produces a strictly positive squared Frobenius residual in both the flat and phased cases. The omitted force gives residual square 0 in the flat case and **1/32** in the phased one. The exact numbers are in [verify.log](verify.log). This finite example uses the minimal connection.

## Which calibrated response survives a local displacement?

The reference copies have u=(1,1,−1,−1), v=(1,−1,1,−1), and connection

    A_i = A + u_i D(A)/4 + v_i T_{s_i} E₂ D(A)/8,
    E₂(q) = Σ_{j<k} (2−2 cos qⱼ)(2−2 cos qₖ).

Here T_s samples at z+s in coarse steps. The reference uses s=0, the rival (4,4,−4,−4). The map remains spatially local, compact, gauge-equivariant, and translation invariant. It chooses a distinguished spatial direction. Kinetic positivity is unchanged since B is still an average of unitary transports and H≥m²I.

**Certified finite identities under the Fourier reduction.** In each u block the two v signs cancel every Hessian cross term involving the translated component. The remaining quadratic term is unchanged by coarse translation invariance of the original Hessian, including any mixing among fine aliases. D″(0)=0. Thus even the complete zero-field determinant Hessian is identical. This matches work and propagation inferred from its Gaussian response with the same gauge prior. E₂ vanishes on purely axial fields. On every previous axial and planar source of period dividing four, even a superposition of these sources, T_s acts as identity on E₂D(A) for finite strengths. Consequently the original AA, PP, AP and PA exposures, their reset controls and all derivatives along that plane agree exactly. The previous identification of v within the constant class remains valid.

**Scope of exclusion.** Within the scalar multiplier class, allow real inversion-even finite convolutions T₁, T₂ as coefficients of the opposite signs within each u block. Require support in [−15,15]³ and the full Hessian match on L=64. On any spatial mode with E₂≠0 there is a transverse fine source with nonzero improved curl. The minimal curvature in that direction is strictly positive by the earlier closed-walk plaquette witness. Polarization in real and imaginary parts handles self-conjugate coarse modes. Hence |T₁(q)|²+|T₂(q)|²=2. Multiplying the residual by E₂ yields a trigonometric polynomial of coordinate degree ≤31 vanishing on all 64³ grid points, including axes. Discrete Fourier orthogonality makes it identically zero. By continuity the norm is constant everywhere. If the union of supports contains a nonzero lexicographic maximum r, the autocorrelation at 2r has only the pair r,−r. Inversion symmetry makes its coefficient a sum of squares, contradicting zero. Therefore only constant taps remain. Lean and Z3 check the endpoint and degree algebra. The Fourier and support arguments are analytic. The displaced rival violates this symmetry assumption. This exclusion concerns the stated scalar-convolution class only.

## A moving exchange sensitive to that displacement

**Certified conditional tree test.** For W=8,16 and L=32,64 take q=(π/2,0,5π/8) with y polarization, p=−q/2+(0,aP/2,0), r=p+q and a=2π/W. The total physical momentum is P=0,2,4. The required halves are missing at L=16,48. The held-out pair uses distinguishable opposite charges of the same tag. Use the exchange graph from (+p,−r) to (+r,−p), where signs denote charges. This probe exchanges the particle and antiparticle momenta. It excludes a possible annihilation graph, other polarizations and loops. It can equivalently be isolated with distinct conserved replica labels and opposite electric charges.

Each unit-charge vertex is J X_i, where b=aP/2, B=Π_sp(2+cos pⱼ)/3, cosh ε=(2+cosh a)/B−2 and

    J = sin b (2+cosh ε)/[(2+cos b) sinh ε],
    R=Σ_j 4 sin²(qⱼ/4),
    X_i=1+u_i R/4+v_i exp(i s_i q_z) R E₂(q)/8.

The [path sum](generate.py) uses axis order x,z,y,time. Each spectator half-angle cosine is identical on both legs, including the independent choices of energy signs. This gives the analytic J above. The reverse direction conjugates X_i. The antiparticle contributes an extra minus sign. With one normalized oscillator of frequency Ω²=Σ[acosh(9/(2+cos qⱼ)−2)/a]² each of the two intermediate energies exceeds the initial value by Ω. The two orderings give the same product −J²|X_i|² and denominator −Ω, each with normalization 1/(2Ω). The resulting coefficient of e²/V is J²|X_i|²/Ω². A one-body contact at this order cannot change both distinct matter momenta.

The translation phase is ±i. At P=2 and 4 tag one's exchanged coefficient becomes **0.5106890753** times its reference value. At W=8, P=2 it changes from .13006428 to .06642241 while the tag mean stays .04960751. At P=0 the numerator vanishes. The stable tag repeat statistic mean(|X|⁴)/mean(|X|²)² changes from 2.11292235 to 1.11489296 when J≠0. At rest its polynomial continuation in the table is unobservable because both singles vanish. The [table](predictions.csv) uses nearest 10⁻¹⁶ ticks. This is a new orientation test of a tree graph. The earlier wire has no transverse matter momentum and cannot be identified with this pair.

## A reflection-symmetric contact escaping the same controls

**Certified second rival.** Return to the undisplaced reference. Add to each H_i a diagonal term t u_i m² f(A,x)/2 with t=−1 or 1. For each spatial coordinate plane take the oriented coarse plaquette angle F at x using two fine steps per edge. Average the following expression over the three planes, the four choices of step signs and the six signed spatial unit vectors l,

    f(A,x)=mean sin²[(T_{4l}−I) E₂ F](x).

The stencil inside the sine is integer-valued on integral windings. This local modification preserves gauge symmetry, independent tag number, cubic spatial symmetry and H≥m²I/2. It vanishes on the full old period-four calibration space and any spatially axial input. Its first derivative vanishes at zero. Its seagull cancels in the summed determinant Hessian because the signs u_i sum to zero and all zero-field inverses coincide. Thus restricting to mirror-symmetric connections alone would miss a genuine contact freedom.

Use the real held y-link wave X=sin(q·x), independent of y and time. Set the fine-link angle to (a/2) α X. Write f=(a/2)²α² f₂+O(α⁴). Each y rim contributes two steps, and averaging the sinusoidal square gives

    mean(f₂)=4 E₂(q)²[(2−2 cos q_x)+(2−2 cos q_z)]/9 = M.

Indeed the only nonzero four-step difference is along z and its squared multiplier is two. [Direct evaluation](generate.py) sums all sites of a 4×16 spatial period. The zero-net-transfer on-shell second insertion changes by t u_i a m² M/(2B sinh ε) after the residues and physical energy conversion. These magnitudes exceed .32 on every held shell. This is an external inverse-kernel insertion. It does not presume that perturbation theory is nondegenerate.

Let F_t be the log determinant summed over four copies per spacetime corner, and G the common zero-field inverse on N corners. In the average over both signs all terms linear in t cancel. At order four in α only the quadratic log term survives relative to baseline,

    (F₁⁽⁴⁾+F₋₁⁽⁴⁾)/2 − F₀⁽⁴⁾
        = −12 m⁴(a/2)⁴ Tr(G f₂ G f₂)/N .

The trace is a sum of |G_xy|² f₂(x)f₂(y). Keeping the diagonal, using G≥I/d₀ and mean(f₂²)≥M² gives a lower bound on its magnitude after including the coefficient, namely 12 m⁴(a/2)⁴ M²/d₀². Thus at least one fixed sign lowers the fourth derivative by at least **11.41** at W=8 or **.048** at W=16, for each box separately. Which sign, or whether one sign works on every grid, is not resolved. The independent Arb checker verifies the analytic coefficient and threshold. The determinant expansion is a finite analytic deduction. The example uses an extra operator permitted by the calibration. No claim is made about its continuum limit or a fluctuating compact vacuum.

## Replay and limits

Run `bash replay.sh` with Lean 4.19.0, Python, SymPy, python-flint and Z3. Independent checks rerun the exact symbolic background and interval calculations, including two forged-reading controls. The [crossed table](cross.csv) has 10⁻¹⁸ units and [ward.log](ward.log) gives outward billionths. External probes use supplied orientations, link normalization, gauge prior, clock and pitch. The same records admit a fundamental metric. Previous gates and failures remain. The manuscript stays on hold.
