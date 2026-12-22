# Which symmetry can actually survive?

## 1. Fix the experiment in theory space

Use four-dimensional nonsupersymmetric Spin(10) with three chiral 16s, canonical positive kinetic terms and finitely many elementary dynamical Higgs multiplets. Use the [0406 subgroup](../LAW-0406/global.md), including its fixed colour and weak roots. All full multiplets run above their thresholds. Demand strict one-loop gauge asymptotic freedom (AF). This is a test of the sign at weak coupling. It says nothing sufficient about the ultraviolet behaviour of the Yukawa or scalar equations.

Write $w=d(6Y)+(r-d)3(B-L)$ with $d>0$ odd, $r=1\bmod6$ and $\gcd(r,d)=1$. Both signs of r are allowed. These are assumptions about a family of circle embeddings. The weights on $Q,u^c,d^c,L,e^c,N^c,H$ are
$$
(r,-r-3d,-r+3d,-3r,3r+3d,3r-3d,3d).
$$
With $Q_{\rm em}=T^3_L+w/(6d)$, the neutron has charge $(r-d)/(2d)$ and the electron has charge $-(r+d)/(2d)$. The proton cancels the electron and the neutrino cancels the neutron. The spinor sign convention in [gates.py](gates.py) uses even numbers of minus signs.

**B's refinement, proved.** By [review #864](https://github.com/prabhatg/no-time-physics/pull/864) the earlier sharp bound needs an equality condition. For a shifted ray put $h=|r-d|\ge2$, even. Then $|r+d|\le h+2d\le h(d+1)$. Equality requires $h=2$ and $r=d+2$, hence $d=5\bmod6$. Conversely these choices are primitive and attain equality. So sharpness concerns the family, not each denominator. Without a gauge budget an arbitrarily small shift remains possible.

## 2. A weight is necessary even for many Higgs fields

Take orthonormal D₅ coordinates, roots $\pm e_i\pm e_j$ and the 10 with weights $\pm e_i$. Use color roots $e_1-e_2,e_2-e_3$ and weak root $e_4-e_5$. The circle vector is $(2r,2r,2r,3d,3d)$. A VEV preserving those generators can use only weights
$$
x=(a,a,a,b,b),\qquad ra+db=0,\qquad
x=k\chi,\qquad \chi=(d,d,d,-r,-r)/2 .
$$
The last step uses half-integrality and coprimality. This torus condition is necessary. Being invariant under raising operators is a further test. If every VEV used just zero weights, all five Cartan generators would survive, contradicting the required rank four. The gauge mass quadratic form is proportional to $\sum_i\|T v_i\|^2$ on each generator T. Positive kinetic terms forbid cancellation between fields. Sequential breaking gives the same necessary constraint on the entire final configuration. The argument concerns an ordinary subgroup stabilizer of the fields themselves, without compensating transformations by broken generators of another gauge group.

## 3. An infinite family fails a finite bound

Normalize $T(10)=1$, $\sum_{x\in V}\|x\|^2=10T(V)$ with multiplicities, by invariance of the trace form and evaluation on the 10. Complexify the real scalar space. A complex field contributes twice the index of one irrep. Call the total S. With $\beta(g)=-b_0g^3/(16\pi^2)+\cdots$,
$$
b_0=\tfrac{11}3(8)-\tfrac23(3)(2)-\tfrac16S=(152-S)/6 .
$$
The sign at equality needs higher orders and falls outside the gate.

For $r\ne d$, $|r|\ne d$ since the negative equality would require $r=-1$ and $d=1$. A nonzero x therefore gives ten placements of the two absolute values. Even sign flips and conjugation in five dimensions supply all 32 signs. The real index obeys
$$
S\ \ge\ 8 k^2(3d^2+2r^2)\ \ge\ 232 .
$$
For $d=1$ the shift needs $|r|\ge5$. Otherwise $d\ge3$ and $|r|\ge1$. This deliberately loose bound already rules out every shift under AF, even before imposing the center. In particular a hypothetical nonzero fraction below $\epsilon$ needs $S\ge24(1/\epsilon-1)^2$ for $0<\epsilon<1$. No experimental bound entered the selection proof.

**Nonemptiness matters.** The only possible primitive direction is now $d=r=1$. Require the original operation to be the center z (phase i on the 16) up to any unbroken gauge transformation. Multiplying back by the inverse transformation shows z must itself fix all VEVs. On a complete faithful 16 the action also fixes the group element. Such weights lie in the root lattice, so a,b are integers of equal parity by $ra+db=0$, with $3a+2b$ even. They are both even. Thus $4\mid k$. Take the positive signs, available in the real space. Lower once along $e_1+e_2$. The positive coroot pairing ensures that weight occurs. The original signs have squared length at least 20. The new weight has two odd and three even entries, none zero, at least 320 signed permutations and squared length at least 14. Therefore $10S\ge32(20)+320(14)$, or **S ≥ 512**. The primary hypothesis fails even before asking for a stable vacuum.

## 4. Sharp versions and independent checks

The [representation reviewer](gauge407.md) improves this to **3696** for rank reduction with the center. See the simplex argument there. The [independent label enumeration](spectra.py) also certifies the bound. With Dynkin labels $a,b,c,l,r'$ put $h=(l+r')/2$ and
$$
\lambda=(a+b+c+h,b+c+h,c+h,h,(r'-l)/2),\quad \rho=(4,3,2,1,0).
$$
Multiply the Weyl factors for $e_i\pm e_j$, take $C_2=(\lambda,\lambda+2\rho)/2$ and $T=\dim C_2/45$ where the numerator means dimension times Casimir. Double this for inequivalent conjugates. Any additional reality constraint could only raise the cost. The labels enumerate both chiralities separately.

For rigor on the stopping rule, dimension and Casimir increase weakly with each label by positivity of the inverse Cartan matrix and the positive-root expansion. A prefix at zero remaining labels must be bounded using the **single-irrep** index, or one must know the conjugation factor cannot drop. In the scan the last two labels can become equal, so prune on the single index and apply the reality factor only at completed leaves. Every ray terminates. Weight convexity gives $\|\lambda\|_1\ge\|x\|_1$. Within 3704 the center-neutral possibilities reaching ten are exactly the conjugate 2772s. Within 151 the only tensor possibilities reaching five are the conjugate 126s. The simple enumeration includes the trivial representation once. A shift would need at least $11/2$ even allowing spinor bosons.

[Freudenthal recursion](weights407.py) computes the complete integral-weight counts of the 2772, 126 and 45 and checks dimension and trace. Multiplying by the color and weak Weyl denominators extracts trivial representations from those counts. Each large irrep has precisely one conventional singlet, of extremal weight $4\chi$ or $2\chi$ up to conjugation. In particular the 16 zero weights counted with multiplicity in the 2772 provide zero such singlets. The aligned extremal vector preserves an SU(5). A second field is needed. The smallest nontrivial center-neutral irrep costs eight. Under the shared sign alone the cheaper real 10 cannot help since it has no neutral singlet. A real 45 works in both cases. Minimum S before a separate light Higgs is therefore **3704** for the center and **78** for a shared sign with external reflection. These are stabilizer minima. No realistic mixing, splitting, or scalar mass inequalities enter them.

## 5. A positive witness for each changed premise

Choose the ordinary $\chi=(1,1,1,-1,-1)/2$. Let A be a real antisymmetric adjoint in the vector representation, $H(A)$ its Hermitian generator in the Cartan power of the 16 with extremal weight $k\chi$, and B a complex field in that irrep. For $k=1,2,4$ use positive coefficients on
$$
\|A^2+a_0^2 I\|_F^2,\qquad (B^\dagger B-v^2)^2,\qquad
\|(H(A)-k a_0 I/2)B\|^2 .
$$
At $A=a_0\,{\rm diag}(J,J,J,J,J)$, J a unit planar rotation, and B of norm v on the indicated weight, all squares vanish. The eigenvalue follows by summing the coordinates. This is the [physical reviewer's construction](cost407.md) after reversing two axes. The centralizer of A is the lifted U(5). It acts on the spinor line as on a decomposable two-form up to determinant phase, hence preserving the line requires the 3+2 block decomposition. The same holds for its powers. Equivalently among difference roots, precisely the within-block pairs stabilize the extremal line. The connected stabilizer has dimension $4+2(3+1)=12$ with the specified circle. The character $\chi$ of the lifted block group is primitive since it is a weight and $\chi/n$ is not a Spin(10) weight for $n>1$. Its kernel is connected. The kernel of $k\chi$ has k components. This explicitly realizes the upper bounds. The uncondensed 10 can have positive mass at this stage. These are tuned renormalizable tree potentials, potentially with flat directions and untested radiative corrections.

* For $k=4$ the full center survives. AF fails. Without AF even a shifted direction can be realized kinematically. Take an adjoint with two distinct nonzero rotation magnitudes of multiplicities 3 and 2. Use the extremal vector on $4\chi$ for that embedding. This integral root-lattice weight is dominant up to the Weyl group, and pairs to zero with the block roots. The same character argument gives the desired connected subgroup. See the large costs in [spectra.log](spectra.log). This is a stabilizer construction only for the shifted examples.
* For $k=2$ take a bosonic global reflection s odd only on the 126. Then z flips B and $zs$ preserves it, with square $z^2$. On the light fields it has exactly the old action. Bare Majorana terms and the usual 126 Majorana Yukawa fail the new symmetry. The shared spin sign survives. The internal gauge stabilizer includes $z^2$ and lacks z. A real 10 brings S to 79. Without s this same gauge breaking loses the required order-four operation.
* For $k=1$ a scalar 16 requires changing the shared spin sign. With the different background described in [cost407.md](cost407.md) the external assignment permits S of 13 including the 10. This is a separate control.

**Exploratory distinction.** Hold the spacetime spin frame fixed. Consider the gauge orbit of the chosen vacuum before electroweak breaking, with no winding of an external global symmetry. Since Spin(10) is simply connected, the homotopy sequence gives $\pi_1(G/H)=\pi_0(H)=\mathbb Z_k$. In the first example a generator has internal phase $\pm i$ on the connected-group singlet $N^c$ and its square gives −1. In the second the internal generator is $z^2$ with phase −1 and its square gives +1. A compensated global transformation is unavailable as a local gauge holonomy. The third has no such winding. This compares group orbits. Extra flat directions can unwind configurations in a larger vacuum manifold. There is no predicted string abundance, stable network or available coherent singlet beam.

## Proof boundaries

[Lean](Work.lean) checks eleven arithmetic implications including the strict budget, the shifted bound given the trace inequality, primitivity, parity, cost inequalities and elimination of the common coupling. Group embeddings, positivity of kinetic matrices, weight theory, one-loop coefficients and topology enter as mathematics or physical premises outside Lean. [Z3](gates.log) checks the reduced integer statements, with one satisfiable positive control. An initial nonlinear modular query timed out. Reducing $ra+db$ modulo two first gives $a+b=0\bmod2$ because r,d are odd. The replacement query checks the remaining implication. No timeout counts as a proof. The spinor examples are finite checks, separate from the general argument.
