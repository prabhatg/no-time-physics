# Vacuum protection, from symmetry to a spectrum

## Why the old candidate fails

The six-dimensional starting action has Einstein gravity, a bulk constant, Maxwell flux of three units, two compact winding scalars and a one-loop stress from twisted fields. Keep the rectangular torus with aspect $L=2.6204687982390857$, $x=e^p$, $\tau=L(z+i e^s)$. The orthonormal displacements at the target in reduced Planck units are $(p,s/\sqrt2,z/\sqrt2)$. In the 4D Einstein frame write energies in $S^4$, with $S=10^6$ GeV and $M_P=2.435\times10^{18}$ GeV. [Frozen parameters](candidate64.json) include the three old stress adjustments and inherited eigenvectors. We make no new adjustment.

$$
V_{\rm cl}=a x+x^2[b(e^s+z^2 e^{-s})+c e^{-s}]+18\pi^2 x^3 .
$$

For $R=|i+j\tau|^2/\operatorname{Im}\tau$ each periodic real bosonic weight contributes $-x^4 F(m\sqrt{R/x})/(\pi R)^3$ per nonzero winding, with $F(t)=t^3 K_3(t)/8$ and $F(0)=1$. Fermions reverse the sign. The three twists select $i=0$ mod 3 in the original hidden sector, with 98,304 bosonic and 393,216 fermionic weights of mass .3 and 3 in units of S. Include periodic neutral weights 9 from $21-12$ for gravity, 52 from $13(6-2)$ for vectors, two winding fluctuations and eight real Higgs components, plus the profile scalar of mass one. The subtractions represent flat gauge and diffeomorphism ghosts.

For sixteen internal Weyl components of unit charge take three chiral zero modes each, plus three Dirac states at each positive level $m_n^2/S^2=12\pi x^2 n$. Zero modes are scaleless here. With the flat local vacuum and gauge terms removed the charged contribution is

$$
V_L=-\frac{16\cdot4\cdot3(12\pi)^2 x^4}{64\pi^2}
\frac{\zeta(3)}{4\pi^2}.
$$

Indeed $\sum n^2=0$ and $\sum n^2\log n=-\zeta'(-2)$ under analytic continuation. The independent heat integral uses $t^{-3}[(e^t-1)^{-1}-1/t+1/2-t/12]$. [Calculation](vacuum.py) and [outputs](vacuum.log) agree to $1.2\times10^{-12}$ relative. Neutral, mediator and charged terms add −84.65316, −1.13193 and −13.15373. Their total displaces both volume and shape. These are free fields with selected local finite terms held fixed. Background flux mixes vector and metric fluctuations. We have no complete gauge-fixed interacting determinant, UV theory or six-dimensional anomaly cancellation. In particular, if every resulting left Weyl doublet has the same unit flux charge, the weak instanton carries 12 units of that charge. A dynamical flux gauge symmetry then needs additional physics.

An integral orientation-preserving cycle change fixing $iL$ would require $c^2L^2+d^2=1$. Only the central signs survive. Reflection in one coordinate flips the flux unless accompanied by another operation and can reverse shear, leaving the area unchanged. The local shape inversion $\tau\mapsto-L^2/\tau$ combined with $p\mapsto-p$ reverses all tangent directions. It fails to act on the integral cycle lattice and does not implement the given winding, twist and interaction assignments. This excludes the proposed ordinary self-map. It leaves more general dualities open.

Exchange two copies of the **response** in normal coordinates as a control. Opposite slopes then cancel. Include the connection correction $H_{33}\mapsto H_{33}-\sqrt2\,\partial_2 V$ from the hyperbolic shape metric. The mixed shape correction vanishes by shear parity. The stationary spectrum is (−2889.33, 736.10, 2436.96). Interpreting the raw off-stationary Hessian as particle masses would be incorrect. The 48 and 96 cutoffs agree in the inherited Hessian within .000062. Step refinement changes individual curvatures by under .000002.

Exact pairing of just the new towers recovers the old local solution at the target to the registered tolerance. Each of the six nonzero small imbalance controls fails the energy cut, even at one part in ten thousand. Removing every determinant leaves +300.448 and a volume slope +795.598. In a separate actual mass variation, a partner 1% heavier than the mediator leaves −.001134 in energy, against −.000113 at .1%. See [local searches](vacuum.json) including a failed root search at −.01. Searches at cutoff 32 diagnose drift only. The registered target uses the more accurate stress sum. No lifetime follows from these tests.

## A symmetry that lets families mix

On each left-handed space an unbroken unitary commutes with both squared mass matrices if the Higgs vevs are neutral. Nondegenerate eigenvalues force diagonality in each basis. With phases $a_i,b_j$, $(a_i-b_j)U_{ij}=0$. A connected graph forces all these phases equal. [The numerical test](selection.log) has a one-dimensional complex commutant, increasing to three without mixing. Only the projective identity among 216 clock, shift, Fourier and phase representatives passes. We grant the whole group for this test. Boundary twists may actually permit fewer transformations. No claim excludes broken flavor symmetries, degeneracies or antiunitary transformations. Compare the [flavor symmetry constraint](https://arxiv.org/abs/hep-ph/0406286) and [magnetic overlaps](https://arxiv.org/abs/hep-th/0404229).

Try an independent four-dimensional $\mathcal N=1$ effective action. A cyclic R generator has superspace charge 1 and superpotential charge 2 modulo even N. Geometry superfields T have charge N/2, stabilizers X charge $2-N/2$, and both Higgs vevs are neutral. A matter charge q for Q requires $2-q$ for both singlets, likewise l for L and $2-l$ for its singlets. The unit instanton sums include the adjoint gauginos and count fermions of charge $r-1$.

$$
I_3=6,\qquad I_2=4-2n_H+9(q-1)+3(l-1)
$$

Here $n_H$ counts Higgs pairs. Color holds even for nonuniform charges because a full-rank up and down determinant makes each combined charge sum zero modulo N. A massive vectorlike pair with invariant mass changes neither phase. For even N greater than two, requiring $N\mid 6$ leaves six. With one Higgs pair, the weak sum equals two modulo three, making simultaneous cancellation impossible. This argument assumes the minimal spectrum, unbroken neutral-Higgs charge assignments and no shifting axion, anomaly inflow or other compensating sector. It does not cover Green–Schwarz cancellation. Compare [discrete R symmetries](https://arxiv.org/abs/1102.3595).

[Scan](scan.csv) over 39,192 joint choices including both spectra finds 18 solutions with a second pair, all at N=6. At q=l=1 the raw sums for color, weak, $(6Y)^2R$, $(6Y)R^2$, linear gravity and cubic R are (6,0,−72,0,−17,7). We use the continuous lift with gravitino contributions −21 and +3 from the degree-six index of $(\mathrm{ch}(T_\mathbb C)-1)\hat A e^{F}$ in four physical dimensions. For a further diagnostic restrict to ordinary spin times the order-three subgroup and apply the mod-3 linear and mod-9 cubic [Weyl conditions](https://arxiv.org/abs/1808.02881) to that lift. The two gravitino coefficients can be represented at polynomial level by four charge-two Weyl fields minus 29 charge-one fields. This is a screening calculation, without a direct spin-3/2 global determinant. One neutral chiral singlet fixes the linear test but fails the cubic test. Seven is the first joint pass **among identical charge-zero additions**. Gauge bundle topology, other discrete phases, gravitational completion and anomalies after adding a breaking sector remain open.

The intact generator permits $XT$, forbids a constant, and forbids masses for the neutral Higgs pairs and these extra singlets. Majorana gaugino masses also break it. It permits a right-neutrino Majorana term at q=l=1. Dirac neutrinos need another selection rule. The model does not derive the observed spectrum. Nor does parity alone fix Yukawa values. A common odd displacement and even holomorphic couplings allow unconstrained constant flavor matrices and quadratic changes. Real reflected profiles below are effective response tests, with no derived supersymmetric compactification.

## Local protection versus global stability

With chiral coordinates in Planck units, divide W by $M_P S^2$. Use Einstein gravity, signature $(-+++)$, scalar kinetic metric $M_P^2 K_{i\bar j}$ and

$$
V/S^4=e^K(K^{i\bar j}D_iW\,\overline{D_j W}-3|W|^2),\qquad D_i W=W_i+K_i W .
$$

Gauge D terms vanish in the background. The symmetric geometry block has $K=\sum(|X_i|^2+|T_i|^2)$ and $W=\sum X_i\lambda_i\sinh T_i$. At the origin W and every F term vanish. Each $\lambda_i^2$ is an inherited curvature repeated four times, giving twelve positive real masses squared in $S^4/M_P^2$. The symmetry enforces the absence of linear terms in this block. Full rank and the values of the three couplings are inputs. Other flat matter directions are outside this result.

For any linear stabilizer form $W=X\cdot f(T)$, set $x=|X|^2$, $v=|W|^2\le x\|f\|^2$. The X derivatives and negative gravitational term give $\|f\|^2+(x-1)v\ge3\|f\|^2/4$. The T square is positive semidefinite. Simple zeros of each sinh fix X to zero there. No negative-energy endpoint exists within this exact potential. The R symmetry **allows** $W=X(T-4T^3/9)-2X^4/9$ in one normalized pair instead. At $X=T=1$ both covariant derivatives vanish and $V/S^4=-e^2/3$. The origin retains the same quadratic spectrum. Existence of a lower extremum does not prove tunneling from supersymmetric Minkowski space. We have no bounce calculation for broken vacua.

Adding a real constant w explicitly leaves the order-two subgroup, with X and T odd. With an optional positive contribution $e^K F^2$ from a constrained sector at nonzero F, $V_0=F^2-3w^2$, and the squared masses are $\lambda_i^2+w^2+V_0\pm w\lambda_i$, twice each. The [13 Hessian tests](breaking.log) agree to .000020 absolute. In anti-de Sitter space negative curvature alone does not imply dynamical instability. A 1 TeV gravitino gives $w=2.435\times10^9$. Achieving a benchmark $(2.3\ \mathrm{meV})^4$ by cancellation alone requires relative precision $1.57\times10^{-90}$. The next calculation replaces that uplift by spontaneous supersymmetry breaking.
