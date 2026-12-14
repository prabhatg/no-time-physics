# Independent software check by finite projection

**Answer for the specified bundle.** The cover has 48 tangent-bundle deformations at each of 1111 and 2211, split equally among the three characters. The quotient has 16. This computation uses separate C++20 code and GMP rational elimination. It shares the Fermat equations, tangent monad and character conventions with LAW-0146. It uses no earlier code, primitive determinant, input cohomology ranks or generator lists. The target counts were known. This checks the mathematical bundle count. It cannot determine whether a historical field inventory used that exact object.

## A different ambient space

Write S and T for the two Fermat cubic surfaces. Project away the last coordinate of each. On each surface this map to a projective plane is finite and flat of degree three. The center misses the surface, and the omitted coordinate satisfies a monic cubic. On the product the pushforward of the line of bidegree (a,b) is therefore

$$\bigoplus_{i,j=0}^2 \mathcal O_{\mathbb P^2\times\mathbb P^2}(a-i,b-j) x_3^i y_3^j.$$

The factors carry their actual characters. Multiplication replaces every overflow cube by the negative sum of the other three cubes. Finite pushforward is exact. Compute the endomorphism complex *before* pushing forward, since a general endomorphism of the nine summands need not respect the multiplication. Only F, the bilinear equation, remains to cut out X.

On the two cubic surfaces let D be the Euler–Jacobian matrix with degrees −1, 0, 1. Divide the two cubic normal rows by three. Its square is FR, where R sends either Euler column to the bilinear normal generator. Take the two-term Koszul algebra with generator e of degree −1 and differential F. The free lift has differential D−eR on generators, extended by graded Leibniz. Its square vanishes. The lift is triangular in monad degree and reduces to the tangent monad on X, hence computes derived endomorphisms over this resolution of the hypersurface. For a homogeneous endomorphism U+eW, of total internal degree p, the two output blocks are

$$DU-(-1)^pUD+FW,\qquad UR-RU-DW-(-1)^pWD.$$

This retains both directions between normal rows. The group weights on x are (0,0,1,2) and on y their negatives. For the full phase take x minus y exponents, including the omitted coordinates, add source coordinate weight and subtract target weight. Normal and Euler generators carry zero weight.

## Elimination and challenges

Use the ordered affine covers on the two projective planes. For each Laurent monomial of the six retained coordinates there is a finite subcomplex of chart pairs, each face nonempty and containing all negative indices in its own factor. There are 64 possible negative supports. For each, obtain a contraction by rational elimination of the entire face matrix, taking independent images, their coordinate preimages and any remaining constant or top class. The code checks the contraction identity on every face. Only pure-sign monomials in each factor can survive. Differential signs use internal degree first, then the two chart degrees.

Descend each surviving generator by subtracting the contracted internal differential repeatedly. The procedure terminates as chart degree drops from at most four to zero. Projection of the internal differential of the descended column gives the reduced differential. The reduced complex has 2906 columns. For **each column**, check that lifting after the reduced differential and differentiating after the lift agree in the full chart complex. Also check square zero, phase conservation, total degree and Serre dimensions. This test would detect a missing high correction even if the final invariant dimension happened to agree.

| Bilinear f | Invariant middle dimension minus incoming and outgoing ranks | Cover H¹ by character | H¹ in each disputed phase, 1122 and 2211 |
|---|---|---|---|
| 1111 and 2211 | 430 − 86 − 328 | (16,16,16) | 56 − 12 − 44 = 0 |
| 1110 | 430 − 86 − 320 | (24,25,25) | 56 − 12 − 42 = 2 |
| 0111 | 430 − 86 − 318 | (26,24,24) | 56 − 12 − 42 = 2 |

A rival with twenty invariant classes would need four fewer independent net constraints. The disputed phases yield no surviving class at the two full-rank points. In the rank-three controls each gains two, while additional jumps elsewhere raise the count beyond twenty. These controls also distinguish zero coefficients at inequivalent coordinate positions. The phase calculation tests the proposed assignments without identifying the original historical cocycles. Neither a physical mass nor integrability follows from these tangent dimensions.

## Replay

Tested with GCC 14.2 and GMP 6.3.0. Keep assertions enabled.

```sh
g++ -std=c++20 -O2 projection.cpp -lgmpxx -lgmp -o check
./check > fresh.log
diff -u projection.log fresh.log
```
