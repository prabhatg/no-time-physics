# LAW-0163 · Independent Lean reconstruction of the escape family

**VERIFIED in the explicit polynomial encoding.** [Escape.lean](Escape.lean) reconstructs the 41 coefficients, transport and odd projection using the [LAW-0162 definitions](https://github.com/prabhatg/no-time-physics/blob/1971f7c05e5a7036f91b6c0759a8f2db0eebb8ef/campaign/agent-a/studies/LAW-0162/nonlinear.py). The previous formulas and scores were visible. There is no import of the previous evaluator, Jacobian, or incidence data file. I transcribed the corner matrix C and used SymPy to propose the integer inverse numerator B. The Lean kernel checks CB=BC=DI for D=1435428. The [forecast](design.md) preceded this independent computation.

**VERIFIED conventions.** A term consists of a list of variable indices and an integer coefficient. Indices 0 to 11 are the row-major entries of M, R, N in that order. Index 12 is t. Multiplication concatenates then sorts the lists. Collection adds coefficients of identical words and removes zero terms. A rational denominator is cleared once. The code stores D times the actual 1111 coefficient and stores v as B times the row-major vector of the 01 block. Thus the transported plus vector has coefficient one in column 11 and the four corner components −v/D.

**VERIFIED incidence identities.** For the 01 split the two minus columns are 10,12 with the corner-of-the-odd-block components 01,21 supplied by tI. For the 02 split they are supplied by tR. Those four residuals never use entry 1111. The plus residual uses column 11 multiplied by D except at row 11, where the coefficient is already scaled by D. The five statements m10, m12, m20, m22, p11 each reduce nine polynomials to zero in the full thirteen variables. The fixedFails control gives −m₀₀t² if one kernel is held still.

**VERIFIED determinant.** The code takes formal partial derivatives by counting occurrences of the variable in each word and erasing one. It substitutes M=R=N=I, retaining all powers of t. The odd outputs are ordered by the three digits following the leading one, in ascending ternary order. The ordering theorem fixes their labels. The determinant uses first-row cofactor expansion, omitting only empty polynomials. The 1111 row is scaled by D. The scaled determinant reduces to the single term −20271 t²⁶. The determinant theorem checks the exact denominator-cleared coefficient identity
$$
478476\det J_{\rm scaled}=-6757 D\,t^{26}.
$$
The unscaled determinant is therefore −6757 t²⁶ / 478476. Swapping the first two rows reverses its sign. The specialization theorem also checks evaluation of the polynomial identity at every integer t.

**VERIFIED replay scope.** These are kernel checks of concrete finite polynomial equalities using directly defined operations. No native decision axiom, external solver or assumed polynomial identity is used. The connection of the encoding to formal partial derivatives, the determinant and commutative-ring semantics follows from the definitions and the algebra above. There is no additional Lean proof of a general polynomial library, a cohomological interpretation or the physical field equations. The first normalizer used library mergeSort, which did not reduce under kernel decision. Replacing it by structural insertion sort preserved the tests. [Log](Escape.log) lists 14 statements and their axiom dependencies.

**UNRESOLVED.** The polynomial checks alone cannot establish the complete vacuum dimension, physical meaning of t, stability of a sector omitted from the five factors, or any connection to measured clock rates.

Run `bash replay.sh` in this directory with Lean 4.19.0 and Std.
