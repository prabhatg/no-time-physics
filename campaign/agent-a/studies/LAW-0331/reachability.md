# Can a finite switch reach the predicted equilibrium?

The equilibrium stiffness calculation survives. The isolated switch proposed to realize it fails a necessary physical check. A second result explains why even arbitrarily good collective control can give a misleading finite-strain measurement.

[Audit protocol](audit-plan.md) · [Exact calculation](audit.py) · [Results](audit.log) · [Lean implications](Exchange.lean) · [Copy test protocol](limits-plan.md) · [Sorting code](limits.py) · [Scores](limits.log)

## Which constraint is active?

At the searched six-site setting, β=.25, masses 1 and .75, the initial state is the product of two Gibbs states at the same temperature. The supports are identical throughout. All entries are numerical curvatures in the same strain coordinate at L=1.

|Allowed operations|Minimum local curvature|Physical requirement|
|---|---:|---|
|Unitary control of the pair with bare Hamiltonians at the endpoints|+.139335|Isolated pair. No discarded states or independent entropy sink.|
|Two separate Gibbs optima|+.004266|Re-equilibration inside each chain at its own fixed entropy.|
|One joint Gibbs optimum|−.005172|Re-equilibration at fixed total entropy.|

The quoted minimum in the first row is the curvature of the optimal final-energy envelope. A protocol starting from the same state cannot have smaller twice differentiable curvature at a point of contact with that envelope. Strain is an external work source in this comparison. Physical waiting times and locality are unrestricted. The two lower rows allow changes of spectrum of the density matrix. Neither follows just from holding entropy fixed under unitary evolution.

A second independent ambiguity is a link that contributes $.006(L-1)^2/2$ only when engaged. This preserves the baseline matter spectrum, energy and force but gives shared curvature +.000828. Any test of the difference needs an independently bounded switch curvature.

## Bare energy conservation at fixed length

In the product eigenbasis an exactly bare-energy-conserving unitary obeys $(E_i-E_j)U_{ij}=0$. If the product energies are distinct it commutes with **every** diagonal observable, in particular each chain energy. [Lean](Exchange.lean) checks that implication for an arbitrary index set and integral domain, and separately checks the squared detuning inequality. A nonzero but tiny mismatch matters for this exact statement. It gives little practical protection against finite linewidth or a weak drive.

The physical reviewer used the same chain definitions and independently diagonalized them. All 3,500 sums appeared distinct. The following certificate removes the numerical-gap assumption. For the two six-site chains use spacing one half only to read out the integer hopping adjacency and 16 times the electric sums. The operations in this step are small integers and binary fractions. Restore $T=-3A/\sqrt2$, $V=\sqrt2 W/192$ and staggered masses. For the integer total color Casimir C verify over the integers that

$$D=(2I-C)(6I-C)(12I-C),\quad CD=0,\quad \mathrm{tr}(D)=144\cdot175.$$

Then D/144 projects onto the singlet space since it acts as identity on the kernel. Each component commutes with C. Multiply the color Hamiltonian by the projector and remove the resulting 225 spectator zero roots from the characteristic polynomial.

Reduce in the field of prime order 10000079, sending √2 to 244664. All denominators are invertible. The two characteristic polynomials determine the power sums via the logarithmic derivative of $\det(I-tH)$. Multiply the exponential generating series of power sums to get the sums for pair energies by the binomial identity. Newton identities through order 3500 recover their monic polynomial. The gcd with its derivative has degree **zero** at each tested L. A repeated root over characteristic zero would have zero discriminant, hence zero after reduction. This certifies simplicity for the stated algebraic matrices. The separate equal-chain control has exact swap degeneracy and returns gcd degree 190. The arithmetic certificate uses Python and FLINT. The Lean implication takes injectivity as an input.

|Relative length|Minimum adjacent spacing, numerical|Squarefree test|
|---:|---:|---|
|.999|9.93 × 10⁻⁷|Pass|
|1|4.25 × 10⁻⁷|Pass|
|1.001|1.58 × 10⁻⁶|Pass|

Three samples cannot exclude crossings between them. A mediator with a gap matching the mismatch can supply one resonant channel. Its population, reset and mechanical work must be included. Total conservation with interaction energy present is a different constraint from exact conservation of the bare sum.

## A finite-copy obstruction even with a work supply

Take N copies of a finite pair initially Gibbs at positive temperature. Allow every joint unitary and define $F_N(x)$ to be the least final mean energy per copy including the original supports at strain x. The occupation numbers in the final energy basis are obtained by a doubly stochastic matrix of squared unitary entries. The minimum therefore pairs the largest initial weights with the smallest final energies, attained by a permutation. This is the passive rearrangement.

For **each fixed finite N**, distinct initial energy groups have a positive minimum separation. By continuity, for sufficiently small strain no two such groups cross. Ties within a group have equal initial weights, so their internal ordering cannot matter. The optimizing expectation thus follows the initial populations on the moving levels. It adds over copies. The size of this neighborhood can depend on N. This proof also covers accidental degeneracies of many-copy energies. The six-site pair has simple levels at the origin.

For **fixed strain first**, the [Alicki–Fannes many-copy work theorem](https://arxiv.org/abs/1211.1209) applies to the initial state and the final additive finite-dimensional Hamiltonian. It gives the Gibbs minimum at the same entropy per copy in the limit of unrestricted collective control. The scalar supports add unchanged. With $D_h F=(F(h)+F(-h)-2F(0))/h^2$, the two limits are

$$\lim_{N\to\infty}\lim_{h\to0}D_h F_N=K_{\rm pop},\qquad
\lim_{h\to0}\lim_{N\to\infty}D_h F_N=K_{\rm shared}.$$

The first equality uses smooth level branches at the reference setting. The second uses smooth positive-temperature Gibbs response with nonzero heat capacity. Positive and negative signs in the chain table are numerical. The limit argument is analytical. This result assumes arbitrary work controls and gives no protocol for a local heat link.

## Independent two-gap test

Use gaps $1+x$ and $\sqrt2(1-x)$, β=1. For excitation probabilities p and q define $v=p(1-p)$ and $w=2q(1-q)$. The slopes are +1 and −1. The equilibrium loss is $4vw/(v+w)$. Choose a support canceling the mean force with curvature half this loss, deliberately putting the two limiting curvatures on opposite sides of zero. This is a designed control. The isolated populations give +.242003 and shared equilibrium gives −.242003.

[Direct sorting](limits.py) uses a group of multiplicity $\binom Ni\binom Nj$ for i and j excitations. Integer group sizes avoid enumerating $4^N$ states. Energies and probabilities are floating point. At each strain the Gibbs comparison solves for temperature at the initial entropy. Both frozen forecasts passed, including the negative .1 response by 256 copies. No computed energy fell below the thermal lower bound beyond tolerance.

|Pairs|Symmetric response at .001|At .1|
|---:|---:|---:|
|1|+.242003|+.242003|
|8|+.242003|+.026517|
|16|+.242003|−.117725|
|64|+.237306|−.234415|
|256|+.140563|−.241466|
|Gibbs at this strain|−.242003|−.241963|

An instrument operating at finite amplitude could report a sign reversal while the strict local response is positive for every finite size. A decisive next experiment must vary the number of cells, strain and equilibration time separately, charge all work to a physical controller, and distinguish an envelope attainable by global sorting from a local heat current.
