# Independent attack · three different mixing ranks on the same spectrum

**VERIFIED linear algebra.** I received the [design](../protocol.md), the published model and prior conventions. The independent implementation uses the hypersurface kernel and a single binary Laurent split. Its generic coefficients differ from the lead calculation. The search for smooth rank drops is exploratory. All three ranks 2, 1 and 0 occur without a jump in the relevant split line cohomology. Thus testing only the spectrum misses an important distinction between complex structures.

## Reduction to 14 rows

**VERIFIED.** Use the simultaneous sign and swap generators and trivial line lifts of [1404.2767, §5](https://arxiv.org/abs/1404.2767). Coordinates are t,x,y,z. Write P for the invariant equation. A positive index counts powers of the second coordinate. A dual index i on a binary line of degree −d−2 means the Laurent exponent pair (−1−d+i,−1−i). The sign of swap includes a minus on each negative factor. All following dimensions are after projection.

* S25 comes from the kernel of multiplication by P from ambient second cohomology of (−4,−6,1,1) to that of (−2,−4,3,3). In the trivial character this matrix M has 12 rows and 15 columns. Its kernel has dimension three at maximal rank. Its source has orbit representatives s indexed by a,b,k,l and their simultaneous complements, with equal coefficients.
* The lepton F45 comes from second cohomology of (0,0,−3,−5). In the weak character its two basis vectors are f indexed by (0,j) minus (1,3−j) on y,z for j=0,2. The up Higgs is ambient, with x polynomial x0 x1 and y Laurent powers (−1,−1).
* The uncorrected F45 and Higgs both occupy the y top overlap. Their product is zero in tensor Čech cochains. Only the correction to F45 contributes. The y degree of P times F45 is −1, so the y coboundary has a unique primitive by separating powers between patches. On chart zero the only useful y powers are (−1,0). Chart one uses (0,−1). Multiplication and residue extraction then give, up to global sign, the two matrices
$$
 B_e(f,s)=(2e-1)\sum_{a,b,k,l,i,j:\ k=e} s_{abkl} f_{ij}\,P_{a,b-1,1+i-k,j-l},\qquad e=0,1.
$$
Missing coefficients are zero. [verify.py](verify.py) checks equality of the two prescriptions on all 21 invariant generators. In these orbit bases the matrices agree even before restriction to the kernel. The mixing rank is the rank of the stacked 14-row matrix G=(M;B) minus 12.

**VERIFIED up control.** The two tens in L2 use the same binary indices as F45, now on t,x. L4 has the two opposite mixed t,x terms with the appropriate relative sign and the z top class. The single hypersurface residue selects x dual indices 1 and 2. Each mixed 24 block is (0,2) up to sign. The diagonal blocks vanish by antisymmetry in the line fibers. This gives rank two whenever the up Higgs survives and restricts nontrivially to the determinant of L2+L4.

## Adversarial geometry tests

**VERIFIED generic and rank one.** [mix.log](mix.log) gives an exact rank-two example and its null vector. [special.py](special.py) supplies a second integer equation with mixing rank one. It was constructed by requiring the first B row to be a linear combination of the 12 M rows. Both have the same cover cohomology for all lines, pairs and differences. All 16 singularity ideals are unit ideals modulo 10007, and none of the 48 deck fixed points lies on either hypersurface. Properness gives the characteristic-zero conclusion. Simpler sign restrictions in [verify.py](verify.py) can also force rank drops but introduce extra fields. They are excluded as unchanged-spectrum tests.

**VERIFIED existence of rank zero in characteristic zero.** A finite-field search supplied the vector in [special.py](special.py). Modulo 7 its hypersurface is smooth and free, every relevant line multiplication differential has maximal rank, M has rank 12 and G still has rank 12. Select the 12 pivot columns of M, denoted I, and the other three J. Set
$$
 F=\det(M_I)(B_J-B_I M_I^{-1} M_J).
$$
These six polynomial equations vanish exactly when the mixing is zero on this open chart. Finite differences with increment 7, divided by 7 and taken modulo 7, compute the true Jacobian modulo 7. In zero-based orbit coordinates 0,1,2,9,10,14 the minor is **2 modulo 7**. Fix all other coefficients at their integer values. Multivariate Hensel lifting gives a root in the 7-adic integers. Four lifting steps are also checked explicitly. The pivot minor remains a unit. Smoothness, freeness and maximal ranks persist by properness and the nonzero minors. Hence this finite-type open solution set over the rationals is nonempty over an extension of characteristic zero. It has an algebraic closed point after base change to the algebraic closure, giving complex examples. This establishes existence without identifying a rational equation. Locally the six conditions are independent in coefficient space. No global codimension claim is intended.

**CONDITIONAL interpretation.** In the extension setting, provided the sole projected Higgs obstruction is this cup, the nonzero extension vectors with a surviving pair constitute the punctured kernel of dimension 1, 2 or 3 respectively before gauge quotient. This calculation by itself checks no stability or F-flatness and supplies no nonzero down Yukawa. Loss of mixing rank alone does not restore viable fermion masses.

**VERIFIED replay.** Run `bash replay.sh` here with NumPy, SymPy and Singular on PATH or SINGULAR set. [special.log](special.log) records the certificates. The witness discovery programs are optional. [search.py](search.py) constructs the rational example. To reproduce the finite-field discovery in a temporary copy, run `python -B small.py`, `g++ -O3 small.cpp -o small`, `./small > candidates` and `python -B find.py`. Replay uses the fixed witness, independent of search ordering.
