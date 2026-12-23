# From irreversible updates to a possible geometry

## What the law assumes

Take a finite real inner product space V of unknown dimension $d\ge2$ as an **internal** response space. The normalized preparations form its unit ball. Every unit n labels a binary question with affine yes probability, certain at n and impossible at −n. An affine function bounded between zero and one on the ball with these extrema has constant 1/2 and linear part $n/2$, by equality in Cauchy–Schwarz. Thus $P_n(a)=(1+n\cdot a)/2$. The ball, sharpness and all questions are inputs. The relation does not assign a position to an event.

An event with unit mark a and positive dose w irreversibly fills the next $2wP_n(a)$ units of each counter n. This is a law for classical intensities. It uses known preparation labels or ensemble probabilities. Simultaneously measuring all incompatible observables on one unknown quantum system would be unjustified. Normalizing by mean over uniform n gives

$$
F(n)=T+n\cdot X,\qquad T=\sum_j w_j,\quad X=\sum_j w_j a_j .
$$

The mean dose increases strictly. This arrow follows from the positive append rule. It is a scalar record mass, with no equation equating it to entropy, energy or seconds. The positive mass can be debited from a supply of blank slots. If a description must be closed at finite budget, stop when supply runs out. There is no microscopic derivation of an erasure cost. All counters share a reference for the questions, an important alignment input across histories.

## What follows without a dimension postulate

Taking the minimum of $\Delta F$ over all questions gives $\Delta T-\|\Delta X\|$. Pointwise inclusion is equivalent to the Lorentz cone. Conversely any such displacement can be made with opposite unit marks parallel to the displacement and doses $(\Delta T\pm\|\Delta X\|)/2$, omitting zeros. When the vector vanishes choose any axis. This converse allows arbitrary real doses. For the unit-step population it only describes the continuous relaxation. At fixed T the slice is a d-ball, with sup norm between profiles equal to Euclidean separation. The cone is derived from the ball and positivity. Its opening in dose units is fixed by normalization. A conversion to m/s would require both a length and a time calibration.

At equal dose the mean absolute register difference is $r/2$ for d = 3 since the directional cosine is uniform on [−1,1]. Thus even a mean count distance is available. A finite set of questions has a polyhedral inclusion cone. For the independent signed axes or the eight cube corners, the largest admitted radial speed in d = 3 is $\sqrt{3}$, although both sets give exact first and second spherical moments. [Numerical checks](order.log) distinguish recovery of coordinates from testing positivity in every direction.

**Irreversibility works in d = 2, 3, 4, 7 and every other finite d.** It cannot do the dimension selection here.

## A stronger hypothesis that selects exactly three response components

Add a connected compact rotation group $G\subseteq SO(V)$ transitive on pure marks. Suppose each oriented mark also generates a reversible control of a probe of the same kind, with dose as parameter. Require a nonzero real linear map

$$
L:V\longrightarrow\mathfrak g,\quad L(ga)=gL(a)g^{-1},\qquad U(a,w)=\exp(wL(a)).
$$

Linearity is a controllable superposition assumption about generators. Transitivity alone does not supply it. The equation says the control axis is fixed by the record mark, with no extra choice of an oriented plane. It prices a reversible memory and an action of controls alongside irreversible growth.

**Conditional theorem.** These assumptions force $d=3$.

* The kernel is invariant. A single nonzero vector in it would put the whole unit sphere in it by transitivity. So L is injective. The sphere image is a single adjoint orbit, diffeomorphic to $S^{d-1}$.
* The positive invariant form $-\operatorname{tr}(AB)$ on this compact matrix algebra identifies the orbit with a coadjoint orbit. At M the form $\omega_M([A,M],[B,M])=\langle M,[A,B]\rangle$ descends through the stabilizer, is nondegenerate by invariance and closes by Jacobi. This is the Kirillov–Kostant–Souriau construction.
* A positive-dimensional compact symplectic sphere has even dimension $2k$. For $k>1$ its second real cohomology vanishes, hence $\omega=d\alpha$ and $\int\omega^k=\int d(\alpha\wedge\omega^{k-1})=0$, contradicting the symplectic orientation and positive volume. Thus $k=1$. A two-point sphere also fails connected transitivity.
* In three dimensions $G=SO(3)$ works with $L(a)b=\kappa\,a\times b$ for any nonzero strength $\kappa$. Conversely the stabilizer of a unit vector fixes only the infinitesimal rotations about that axis, and transitivity sets a common strength. The assumed connected action leaves a choice of orientation. Covariance under all reflections with polar marks and an ordinary scalar strength would forbid this map.

This is an algebraic consistency condition for any nonzero strength, **not a dynamical attractor**. It also excludes using a seven-dimensional cross product in this way. A direction-dependent skew map merely in $\mathfrak{so}(V)$, outside the Lie algebra of the chosen transitive symmetry, need not satisfy the proof. The symplectic argument is analytic. See [precedents](prior.md).

### A price of this selection

If the final aggregate F suffices to determine the total probe rotation, exchanging two updates cannot matter. Differentiation at zero dose would force $[L(a),L(b)]=0$. Differentiating equivariance along $\exp(sL(a))$ gives $[L(a),L(b)]=L(L(a)b)$. Injectivity now forces every generator to vanish. Therefore the added mechanism that selects three requires some **order information beyond the counters**. It is possible to retain a separate path-dependent probe or full history. This does not imply the records at different places can communicate. See the [laboratory control](lab.md).

## Time separately

In d = 3 represent the profile by $H=(TI+X\cdot\sigma)/2$ with Pauli matrices. The eigenvalues are $(T\pm\|X\|)/2$. The interval $\tau=2\sqrt{\det\Delta H}$ is the familiar square root of $\Delta T^2-\|\Delta X\|^2$ if we choose the determinant-preserving group and this normalization. The positive cone by itself permits dilations. The append measure and initialization already privilege a frame.

Two opposing unit steps each have zero interval while their endpoints have interval 2. Even restricting to timelike steps cannot repair endpoint additivity. Let an invariant scalar of a future displacement depend on its proper length by f and be additive for all successive displacements. Two rest steps of length a give $f(2a)=2f(a)$. Two steps $(2a,\pm\sqrt3\,a e_1)$ give $f(4a)=2f(a)$. Four rest steps give $f(4a)=4f(a)$. Hence f vanishes. Physical proper time accumulated **along a specified path** has no such endpoint-only requirement. Count T is additive and monotone in the chosen frame. Neither fact derives a material clock or a universal tick.
