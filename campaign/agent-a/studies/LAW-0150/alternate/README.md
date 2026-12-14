# A second contraction for the four shape gradients

**All four weight-one shape derivatives vanish in the fixed-jet test.** Work with the original repaired ordinary jet at 0111, zero charged fields and $q^3=2$. This recomputes the four numbers used in the delayed-motion argument. No moving-geometry exclusion or physical interpretation follows solely from this test. The conversion to gradients assumes the same mixed Hessian comparison and common trace normalization as [the parent calculation](https://github.com/prabhatg/no-time-physics/blob/d1e00fedeea8c5fb98c9d29f15c1c4b34cc71234/campaign/agent-a/studies/LAW-0149/shapes.md).

| Shape | Bare fifth derivative coefficient, two cup orders | Contribution from lower boundaries | Sixth gradient coefficient, either order |
|---|---|---|---|
| $X_0$ | $0,0$ | $0,0$ | $0$ |
| $Y_0$ | $0,0$ | $0,0$ | $0$ |
| $b_{01}$ | $-330,42$ | $330,-42$ | $0$ |
| $b_{10}$ | $4,-82$ | $-4,82$ | $0$ |
| $X_1$ control | $-19q/2,-23q/2$ | $q/2,5q/2$ | $-3q/2$ |

Here “fifth” denotes the coefficient of $t^5$ in the derivative along the deformation, so integration divides by six. All earlier tested coefficients vanish after descent. The nonzero control is consistent with $-T^2/3$ for $T=-3q^2/2$. Both bare bilinear residues would give spurious conclusions.

## What changed

The original [ambient model](ambient.py), [jet basis export](export.py), [bundle kernel](cochain.hpp), five-component grading and prescribed bundle jet are shared with LAW-0149. Rebuilding the *same* bundle cochains through five keeps the target fixed. Every bundle equation is checked by applying the differential. This internal cross-check knew the parent values.

The new twisted descent in [second.cpp](second.cpp) reduces the second projective factor **first** and takes the **last** available regular vertex on each factor. The first calculation used the opposite factor order and first vertices. [last.py](last.py) recomputes all 90 image pivots for this homotopy. The C++ solver uses the same choice, applies the full differential to each returned primitive, and requires exact cancellation in the retained weight spaces. The original kernel's primitive routine is used only to prepare the common bundle jet.

The second evaluator rewrites the shape variation including the Koszul and gradient terms. It composes cups by indexing the right factor. Its sign moves the left matrix across the right exterior degree and uses exterior multiplication in left-to-right order. This is the equivalent tensor convention to the original implementation with reversed exterior blocks. For each terminal product it also matches complementary Laurent exponents, faces and matrix indices directly. At orders one through four this pairing agrees with the residue of the explicit product.

For each shape $U$ and each product order form $P=A'(UA)$ or $(UA)A'$. With $d_A=d+[A,-]$ the products are closed modulo $t^6$, since $d_A A'=O(t^5)$, $UA=O(t)$ and $d_A(UA)=O(t^6)$. Through order four solve

$$
dT_n=P_n+\sum_{i=1}^{n-1}(T_{n-i}A_i-A_iT_{n-i}).
$$

At five read the residue of the same right hand side by sparse matching. No choice of fifth primitive enters. The only invariant degree-three class has weight $E=(0,0,0,0,2)$ and the ordinary residue kills boundaries. Start with $E$ at **each** degree, then recursively include every predecessor obtained by subtracting the weight of a known bundle coefficient. This uses no predicted list of allowed derivative orders. The retained weight counts at degrees one through five are 23, 16, 9, 3 and 1. Homotopy and differential preserve weight. The separate primitive-independence test with all 26 degree-two classes remains in the parent calculation.

## Replay

Run **bash replay.sh** here with Python 3.12 and GNU C++17. The script builds in a temporary directory, traps signed overflow and compares all four logs exactly. [second.log](second.log) stores triples in the basis $(1,q,q^2)$ scaled by $12^{n+1}$ at order $n$. [check.py](check.py) recovers exact coefficients and verifies 50 values plus eight bare controls. [check.log](check.log) gives the unscaled table. The arithmetic verifies the second contraction on this prescribed jet. It leaves the underlying geometric model, the moving cyclic comparison and the generalization to arbitrary velocities conditional.

## One more shape derivative

For the new first velocity in $Y_1$, [extend.py](extend.py) increases the recursion to a sixth primitive of the original bundle jet and the sixth coefficient of the derivative. It supplies the second cubic monomial with indices 5, 6, 7. This extension is a separate check beyond the four requested gradients. The sixth solved bundle cochain and earlier corrected zero residues are necessary. [The log](eta.log) records both orders. In units of $12^7$ the raw terminal values are $-271/3$ and $-1472/3$, canceled exactly by lower boundaries. Integration therefore gives a zero coefficient of the seventh shape gradient in the assumed comparison. The replay also checks these additional logs.
