# Can two finite diamond sizes recover the linearized Einstein equation?

**VERIFIED within a continuum model.** In 3+1 Minkowski spacetime take every ball center, ten specified inertial frames and radii R and 2R. The weighted constraints from first-order entanglement equilibrium determine the entire residual tensor, without a zero-radius limit. Using only R in these frames can miss a static shear perturbation. The inverse problem amplifies short-wavelength errors by up to four powers of spatial frequency. Knowing the marginals agree on intersections is far weaker than imposing equilibrium.

## What is supplied

**CONDITIONAL.** Supply a smooth metric perturbation of flat space with signature −+++, proper volume, area entropy density η in nats per area, a conformal vacuum with the local ball modular Hamiltonian, and a common stress perturbation. Impose stationarity of generalized entropy to first order along physical perturbations at fixed spatial volume in each ball. Use natural units. The split into geometric area variation and matter state variation on the flat background is a hypothesis about renormalization and which terms can be neglected. Additional curvature functionals, gauge edges, matter shape terms or entropy production may change it. Compare [Jacobson](https://arxiv.org/abs/1505.04753), [Casini, Huerta and Myers](https://arxiv.org/abs/1102.0440), and [Bueno et al.](https://arxiv.org/abs/1612.04374).

**VERIFIED geometric identity.** For a spatial ball B with unperturbed radius R, unit normal to the slice u, spatial metric perturbation h and outward radial unit vector n, put $f=(R^2-r^2)/(2R)$. Any first-order normal displacement of the sphere cancels from $\delta A|_V=\delta A-2\delta V/R$ since its mean curvature is $2/R$. On a flat slice the background extrinsic curvature is zero. Hence, with spatial trace h below,
$$
2\delta G_{uu}=\partial_i\partial_j h_{ij}-\nabla^2 h,
\qquad
\int_B f\,\delta G_{uu}
={1\over2}\int_{\partial B}(h_{nn}-h)+{1\over R}\int_B h
=-\delta A|_V.
$$
Integrate twice using $f|_{\partial B}=0$, $\partial_n f=-1$ and $\partial_i\partial_j f=-\delta_{ij}/R$. No constant-gradient or constant-curvature approximation is made in this linear identity.

**CONDITIONAL matter step.** The flat CFT first law gives $\delta S_{\rm matter}=2\pi\int_B f\,\delta T_{uu}$. Equilibrium therefore requires $\int_B f E_{uu}=0$ for $E_{\mu\nu}=\eta\delta G_{\mu\nu}-2\pi\delta T_{\mu\nu}$. These linearized equations omit a varying vacuum reference. The reference cosmological term and any homogeneous subtraction protocol must be fixed separately. The coefficient in $M^2\delta G=\delta T$ is $M^2=\eta/(2\pi)$, or equivalently $G_{\rm Newton}=1/(4\eta)$. A positive η makes the tensor sign attractive in the dynamical Einstein completion. The value of η was supplied. The first law itself follows from a modular-state identity and cannot supply equilibrium, η, boundary conditions, gravitational commutators or a propagating quantum state.

## Finite-radius theorem and its cost

**VERIFIED.** Fourier transform over all spacetime translations of a ball at fixed orientation. For four-wavevector k, $x=R\sqrt{k^2+(u\cdot k)^2}$ is the rest-frame spatial frequency times R. Divide the ball integral by $\int_B f=4\pi R^4/15$. The multiplier on $E_{uu}$ is

$$F(x)=15{(3-x^2)\sin x-3x\cos x\over x^5},\quad F(0)=1,\quad F(x)=1-{x^2\over14}+O(x^4).$$

With $D=x^4+3x^2+9$, the following inequality holds at all real x.
$$
|F(2x)|+\tfrac14|F(x)|\ \ge\ {135\over16D}.
$$
To prove it, write $A=3-x^2$, $B=3x$, $C=3-4x^2$, $H=A\sin x-B\cos x$ and $z=(A+iB)/\sqrt D$. Both z and $e^{ix}$ have unit modulus. Hence $|e^{2ix}-z^2|=2|H|/\sqrt D$. The functional $w\mapsto C\,\mathrm{Im}\,w-2B\,\mathrm{Re}\,w$ has norm $\sqrt{C^2+4B^2}\le4\sqrt D$. Its value at $z^2$ is $[2ABC-2B(A^2-B^2)]/D=18x^5/D$. At $e^{2ix}$ it equals $H(2x)$. Apply the triangle inequality, divide by $|x|^5$ and restore the two prefactors. At zero check by continuity.

**VERIFIED inversion.** At least one gain is ≥ $27/(4D)$. On each mode estimate $E_{uu}$ from the weighted sum of the two observed normalized residuals with weights $F(x),F(2x)$ divided by $F(x)^2+F(2x)^2$. This formula also works distributionally with smooth multipliers on compact Fourier patches. For independent equal-variance errors its noise factor is at most $4D/27$. With correlated errors use the actual covariance, or bound deterministic errors by their two-vector norm times the same factor. No benefit from independence of overlapping records is assumed.

**VERIFIED ten-frame completion.** Use velocities $0,\ \pm e_i/2,\ (e_i+e_j)/2$ with $i<j$, each u normalized. The ten rows of $u^\mu u^\nu$ on symmetric tensors in diagonal then lexicographic off-diagonal order have determinant $512/729$ and inverse maximum absolute row sum 7. Thus zero residuals in all twenty ball families imply $E_{\mu\nu}=0$. Conversely zero E passes all families. These are twenty *continuous families of translated records*, not twenty readings. A bounded region, finite sampling, missing orientations or inaccessible modular weights can defeat reconstruction.

## Adversarial controls

**VERIFIED blind shear.** Take $h_{xy}=h_{yx}=\varepsilon\cos(kz)$ static and $\delta T=0$. Only $\delta G_{xy}=\delta G_{yx}=k^2 h_{xy}/2$ survives. This is a conserved off-shell residual. Among the ten normals only the xy boost sees it. That boost leaves the spatial wave number unchanged. Choose $kR=5.76345919689455$ at the first positive root of F. Every R-ball then passes falsely in these ten frames. The larger ball transmits 0.006961334 of the projected residual. More orientations could detect this mode at a single R. A pure density mode in the rest frame also has the blind shell, but some boosts change its projected wave number. At any positive root, $F(2x)=135/(16D)$ exactly. The inverse loss really reaches order $x^4$ along the root sequence. By $x\simeq94.216$ amplification exceeds nine million. This is an ill-conditioning bound in the ideal continuum, not evidence that ultraviolet modes are physically recoverable.

**CONDITIONAL nonconformal challenge.** An additional homogeneous entropy contribution proportional to $R^{2\Delta}$ produces normalized residual proportional to $R^{2\Delta-4}$. For $\Delta=3/2$ doubling the radius halves the correction. A constant fitted shift that cancels it at R leaves half its magnitude at 2R. This is a diagnostic of a different power law, not a consequence of the conformal first law. [Casini, Galante and Myers](https://arxiv.org/abs/1601.00528) obtain such terms involving scalar expectation values in holographic examples. A squared expectation perturbation about zero can begin at second order. The linear theorem neither proves nor excludes that effect. A higher-curvature entropy and generalized fixed volume can instead lead to higher-derivative linearized field equations, as in [Bueno et al.](https://arxiv.org/abs/1612.04374). Shared centers and agreement of local records alone cannot pick the entropy functional.

**UNRESOLVED microscopic step.** To turn this into a test of the causal-order proposal, derive the operators for both modular energies and geometric terms on the *same* records. Holding one cutoff, compare a nonzero signed shear response in both radii and multiple boosts. Require gauge consistency on intersections and independent stress calibration. Vacuum TT solutions have $\delta G=0$ and pass even with arbitrary homogeneous radiation. A separate state and retarded source law remain essential.

**VERIFIED replay.** Run bash replay.sh. [Initial design](protocol.md) and [shear extension](extension.md) are hashed. [SymPy, Arb and Z3](check.py) check the multiplier, tensor symbols, rational frame rank, root brackets, two-radius bound reductions and controls. Independent radial quadrature uses 64 digits. [Logs](check.log). [Lean](Ball.lean) checks eight algebraic reductions, with [axioms](Ball.log). The geometric, operator and Fourier arguments remain analytical. No certificates establish an entropy law for observed matter.
