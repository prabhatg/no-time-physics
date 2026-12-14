# Computing the singlet action without the primitive determinant

## Vacuum and observable

Use two Fermat cubics in projective three-spaces, cut again by $F=\sum f_i x_i y_i$. The generator of order three has weights $(0,0,1,2)$ on x, opposite on y. The visible bundle is the tangent bundle. The connected gauge group after a color-center Wilson line is $SU(3)^3/\mathbb Z_3$. The [original projection](../LAW-0145/spectrum.md) explains the gauge convention.

All four cases are smooth. For a singular section the partial derivatives of F would be proportional on each factor to the respective Fermat gradients. A zero proportionality would put a cubic point on a single coordinate axis or require all coordinates zero. With both nonzero the supports coincide, exclude any zero coefficient, and require a nonempty sum of positive $f_i^3$ to vanish. The fixed locus on each cubic consists of the three points on the repeated-weight line. At these pairs F cannot vanish for the tested coefficients, including when exactly one of the first two weights in F vanishes. The cover is simply connected by Lefschetz and the residue is invariant. The two zero-coefficient examples differ by which orbit loses a term.

At large radius use the holomorphic Chern–Simons cubic. With $V=TX$ on the cover, a neutral deformation $\eta$ acts by composition

$$H^1(\mathrm{End}\,V)^G \otimes H^1(V)_k\longrightarrow H^2(V)_k.$$

Serre pairing with $H^1(V^*)_{-k}$ gives the coefficient of $\bar z\,\eta z$. The bar labels a conjugate representation. We compute the map over the rationals and extend scalars to complex numbers. Kinetic metrics change physical masses. Invertible field normalizations preserve ranks. We assume a fixed polarization, no charged condensates, no instantons or extra superpotential, and fixed geometry in each calculation. Neither gauge invariance nor anomaly cancellation determines these entries.

## Free resolution on the product of projective spaces

Use the Euler columns, eight coordinate columns and three normal rows of the tangent monad, in degrees −1, 0 and 1. The rows are the x squares, the y squares and the two gradients of F. Rescale the first two normal generators to remove the factor three. Write P and Q for the cubics. The composition on ambient space has columns $(P,0,F)$ and $(0,Q,F)$. Ignoring this composition would invalidate a calculation of higher maps.

Take the Koszul algebra K of the three equations, with exterior generators of degree −1, negative equation multidegrees and differential $(P,Q,F)$. Lift the monad to the free graded K-module by adding to its two columns the negatives of $(e_P,0,e_F)$ and $(0,e_Q,e_F)$ in the normal rows. Extend by the graded Leibniz rule. The square vanishes since the new differential cancels the two columns of the composition and there are no further paths. Filtering by the monad degree gives a finite triangular free resolution locally over K. The equations form a regular sequence, so reducing K to the structure sheaf on X recovers the original monad. Thus the K-linear Hom with graded commutator differential computes derived endomorphisms, retaining both directions between normal summands. Taking the module itself computes charged cohomology.

In [ambient.py](ambient.py), a key $(i,j,k,x)$ denotes input, output, exterior mask and eight Laurent exponents. The coding convention labels Euler sources 0–1, the middle 2–9 and normals 10–12. Input −1 denotes a section. The phase is the x minus y multiexponent, plus source coordinate weight minus target coordinate weight. All equations and Koszul generators are invariant under simultaneous independent cube roots on x and inverse roots on y. Testing preservation of this full phase is stronger than testing just the quotient.

## Including higher maps

Use the tensor of two ordered affine Čech covers. At each Laurent monomial the allowable nonempty chart subsets contain its negative support. Nonnegative exponents give a constant section, all negative give the top cochain, and mixed signs give a contractible complex. Remove the first vertex outside the negative support with the ordered sign to contract, except when that leaves an empty face. For degree zero project at chart zero and reinsert the constant. For the product take $h=h_x\otimes 1+i_xp_x\otimes h_y$ with the graded sign. Then $dh+hd=1-ip$ for the Čech differential.

Let $\delta$ denote the internal differential with totalization sign. Eliminate the contractible faces by finite substitution, equivalently the homological perturbation formulas

$$I=(1+h\delta)^{-1}i,\qquad D=p\delta I,\qquad P'=p(1+\delta h)^{-1}.$$

Every power lowers chart degree. Starting with at most six, all expansions terminate. This computes all higher corrections without guessing spectral sequence degeneration. Every column is checked for the correct phase and degree, internal square zero on the included generators and $D^2=0$. Rational column reduction produces representatives, images and quotient coordinates. The transferred End dimensions are 239, 1278, 1278, 239. See [all ranks](cup.log).

Each input charged mode has a polynomial normal representative. Evaluate the lifted endomorphism on this section and retract with $P'$, then reduce modulo boundaries. [cup.py](cup.py) checks closure before retraction for every invariant representative and product, including zero. [Sparse data](couplings.csv) lists every nonzero coefficient. Zero-based singlet indices follow the invariant basis order of the code. Column and row indices are global within their respective charged spaces. The four digits in f are coefficients, not characters. Sector 0 is L, 2 is Q and 1 is its partner.

A nonzero minor needs a matching of its rows and columns. [Z3](queries.smt2) excludes larger matchings, even with arbitrary entries on the support. [Rational ranks](solver.log) exhibit a single vector per geometry attaining all three bounds before flatness. Counts of edges alone cannot certify attainment with shared singlets.
