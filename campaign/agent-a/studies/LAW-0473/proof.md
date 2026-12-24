# Three slots and the distinction between a process and its scores

## Operational premises

Write $U_i=x_i\oplus r_j\oplus r_k$ for distinct sites. The source supplies independent uniform r on open raw choices x. Flag pattern a belongs to $\{0,A,B,C\}$. Write $Q_a(U)$ for the marginal logical kernel. The retained flag at i is independent of its own logical input at fixed others. Require the same one- and two-site record laws as uniform common noise. At fixed local references and choices at i,j the missing reference toggles both logical bits and the missing raw input randomizes the third. Only the constant and ij parity can remain. The latter is absent for both flags by the no-own-input assumption. Exclusivity then fixes the full pair law once each flag has mean 1/4.

There are three copies of the same marginal. The conditional pattern kernel W need not be their product. For each fixed set of settings it is a nonnegative probability table. A valid process has total mass one after connecting any local responses from incoming flags and references to outgoing bits. Unlike ordinary forward use, such a connection may close a loop. Arbitrary local response means all choices within one lab, and no unmodelled communication between labs.

There is no loss in using W on logical inputs. Average over the simultaneous changes $r\mapsto r+h$, $x\mapsto x+Kh$ in each slot, where K is the parity mask. These are mixtures of fixed local relabelings that preserve the score, calibration and normalization tests. The invariant kernel is W divided by $8^3$ on the raw references. A reference already fixed before the experiment must instead give a valid conditional process for each value. A bound proved for the larger private class is an upper bound for that stronger class.

## Nonnegative certificates

The basis on a slot consists of parity characters $(-1)^{m\cdot U}$ times either 1 or the indicator of one of three raised flags. Inverting the indicator basis sends each flag coefficient i to the difference vector $e_i-e_0$ and the constant to $e_0$. A three-slot coefficient has three frequency masks and three indicator labels. The following tests remove coordinates exactly.

1. Normalized rows exclude nonconstant pure setting terms. The empty coefficient is one. The one-slot flag means are 1/4. A single-slot term for i cannot involve its own bit.
2. Choose a nonempty terminated set T. Let S be the union of the sites touched by its frequencies. Require at least one nonzero terminated frequency. When S is full, or every terminated frequency has even weight, set the coefficient to zero if every nonconstant indicator in the terminated slots belongs to S. Indicators in retained slots are unrestricted. For pre-existing references remove the even-weight exception.
3. To obtain the largest class used for the upper bounds take T to be all slots or any pair. To impose consistent removal of a single slot as well, also take every singleton T. The two tests are distinct. An indicator may be at a site activated only by another terminated slot.

For justification, write each site's stochastic response as a perturbation of the uniform response by a nonconstant character of its outgoing bits times any function of its incoming data. Each nonconstant multilinear coefficient in the product must vanish. An inactive site's private reference averages an odd-weight character to zero. With no such obstruction the active sites can absorb the reference phase in their input functions. Products of indicator functions cover every possible active flag restriction by exclusivity. This proves necessity. The reverse expansion proves sufficiency. The retained coordinates are tested separately because the target is an unchanged distribution.

For the primary score average over permutations of the three slots and cyclic site relabelings. Out of $32^3$ raw logical probabilities this leaves 2,004 row orbits. The surviving parity coefficients have 498 orbits including the fixed coordinates. For the second score one can use all site permutations and simultaneous complement of all three bits. The program uses 555 rows and 156 coefficients. Under a complement some characters acquire a minus sign. A coefficient fixed by a symmetry that reverses its sign must be zero. [explore.py](explore.py) constructs these invariant spaces. The decimal word indices in the physical examples use A as the high bit. In the three-slot parity routine A is bit 0. The conversion is explicit.

Let h be the remaining coefficient vector with the fixed entries inserted. The row probabilities are $Ah\ge0$ and the twelve single-site edge values are $Bh$. A cube edge is a pair of words differing only at the flag's own site. Define $S_1$ as the sum of the three target flag probabilities for the original score. Define $S_2$ as the sum of the six edges where the other two bits differ. Each edge contributes twice on the six mixed words. Thus **both** probabilities are $S_j/3$.

|Certificate|Identity verified on the entire constrained coefficient space|
|---|---|
|[three.cert](three.cert), 526 positive weights|$\sum y_i(Ah)_i=317856(2/3-S_1/3)$|
|[majority.cert](majority.cert), 91 positive weights|$\sum y_i(Ah)_i=160(11/5-S_2)$|

These are integer equalities after clearing the fixed quarters. [gate.py](gate.py) checks each column of the identity, then Z3 excludes a larger score with the complete list of positively weighted rows as nonnegative real variables. No sampling of feasible tables or inference from optimizer tolerance is needed. At two uses the verifier reconstructs the two LAW-0472 integer programs from the source and verifies both sides of their optimality certificates. The formal scope is described in [replay.md](replay.md).

## Lower witnesses

For the primary optimum take a fixed-order circuit. A always returns 0, B copies X, and C returns $(1-X)Y$. Choose a cyclic relabeling uniformly. Also allow simultaneous reversal of the cycle and bit complement with equal probability. Draw the order once for the whole block. This gives the [table in sixths](gate.log), scores 2/3, and works under fixed references and all subset removals. Its inputs are logical. With clamped references the raw setting translations are fixed labels. Removing a slot does not reweight a mixture because each component separately has mass one.

For the second optimum [alternate.cert](alternate.cert) gives a full integer table with denominator 120. [counter.py](counter.py) tests it directly without the Fourier program. With s slots terminated each site maps $2^s$ incoming flag words into $2^s$ outgoing settings. A constant response and every one-entry change give an affine basis of $1+2^s(2^s-1)$ maps. By multilinearity, testing all triples suffices. All **185,193** joint normalization tests, **2,197** pairs-of-slots termination tests and **27** singleton termination tests pass for each retained coordinate. Permutations cover all slot labels. Fixed references are absorbed by setting relabeling. A separate construction for all N is in [finite.md](finite.md).

## Why the second test is stronger here

For any deterministic process with a first incoming flag, that flag is already fixed before the site's own choice. If it is raised, at most four of six mixed inputs win. If it is absent, fix the value of the first input. Now the second site's identity and incoming flag are determined. If it is raised, its other two inputs must differ to win, leaving at most two mixed words on this slice. If it is absent only the last site can win, again on at most two words. Summing the two slices gives at most four. Mixtures preserve the inequality. The bound also allows adaptive later order. Randomized causal circuits or ordered quantum instruments with genuine classical incoming records obey the same conditional argument. [Z3](counter.log) checks the deterministic decision tree.

A site that reads its own setting before generating the flag evades this proof. An exact [25-term mixture](mimic.cert) over the fixed-order scoring strategies from LAW-0472 reproduces the entire asymmetric three-slot example's **one-slot** table under that timing convention. The proof checks the probabilities one by one. This mimic does not establish equivalence of the full three-slot process under feedback. The claim is a separation of two operational models, not evidence for retrocausation.
