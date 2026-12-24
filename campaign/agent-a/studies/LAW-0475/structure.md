# What equality forces

## Premises and conclusion

In slot s three sites make independent fair binary choices. The logical word is U. At most one site receives a raised incoming flag. Write $a_s=0$ for a registered empty slot and $a_s=i$ for the single flag at i. A site may wire all its positions together by an arbitrary stochastic map from its incoming column to its outgoing column. Require normalization under these maps and unchanged retained probabilities after any subset is closed. The [parent proof](../LAW-0474/theorem.md) explains the optional reference mask. For physical interpretation clamp the reference bits in advance. Use the same average score p on mixed words and the same empty fraction e on all words as there.

Suppose $N\ge2$, $1/(4N)\le e\le1/2$ and the source attains the middle plane

$$p=\frac23+\frac{2(1-2e)}{3(2N-1)}.$$

**Theorem.** Average the two complementary logical inputs independently in each slot, retaining all labels and the full output. The resulting kernel is exactly a mixture of the following processes.

* With weights $L_i\ge0$ one site i listens in the entire block. Its flag is raised exactly when its two partners differ.
* With weights $R_s(b)\ge0$ select one slot s and a string b of fixed nonempty flags for every other position. In s return empty on a uniform word or choose a majority site with equal probabilities on a mixed word.

The weights sum to one. Additional calibration constraints on individual sites or positions still apply. The total listener weight is $\lambda=(4Ne-1)/(2N-1)$. Conversely these processes and their mixtures satisfy the closure rules and attain the plane at the corresponding e. Existence was known from LAW-0474. Necessity after the stated averaging is the new step. This does not identify a microscopic draw inside a device. In particular it leaves open differences between complementary inputs.

## 1. Equality on weighted rows

Use $t_i=(-1)^{U_j+U_k}$ at each position. The three t signs have product +1. At a zero use coordinates $h_i=-t_i$ for all three colors. At an i flag only $h_i=t_i$ matters. For a fixed output a, write Z for its empty positions and $A_i$ for its i flags. The parent Fourier reduction gives

$$
 W(a|t)=c(a)+\sum_i g_{i,a}(h_i),\qquad
 g_{i,a}=\sum_{\emptyset\ne S\subseteq Z\cup A_i}
 b_{i,S}(a_{\bar S})\prod_{s\in S} h_{i,s}.
$$

Only per-slot complements have been averaged. No permutation of slots or sites is necessary. The reason is that single-slot closure at parity i leaves the output difference $e_i-e_0$ on that slot. Two different nonzero parities would activate all laboratories under grouped closure and their coefficient must vanish. The product of h signs incorporates the output differences. The coefficient in a given support knows **only the exterior output**.

The positive row sums A and B of [LAW-0474](../LAW-0474/theorem.md) vanish at equality even without permutation averaging. Indeed each singleton has the same multiplier $2N-1$. If $\beta_{i,s}$ is its coefficient summed over the exterior, then $p=2(1-e)/3-2\sum_{i,s}\beta_{i,s}/(3N)$. This follows by counting the four words per site where the partners differ. Thus the same average e and p give the same zero slack. By nonnegativity, every row given positive weight must vanish.

Let $D_i\subseteq Z$ denote the zeros with positive h at i, and $B_i\subseteq A_i$ the flags with negative h at i. A zero has either two positive signs or none. The two certificates give these specific support facts.

1. For any nonempty $D_i$, B permits that set and arbitrary signs on the i flags in some zero-weight-probability rows. For one zero choose the pair containing i. For at least two zeros use B's active draw. Its marginal at i is a uniform forced positive zero followed by independent flips of probability 1/3 elsewhere. Hold the other signs fixed and vary the i flags. For fixed nonempty $D_i$, $g_{i,a}$ is therefore independent of $B_i$.
2. For at least two zeros B permits two different positive pairs on two zeros, covering all three colors. Other zeros may have no positives.
3. For $1\le |Z|<N$ the first part of A permits a single positive pair on one zero and all other zeros negative. The absent color i then has $D_i=B_i=\emptyset$. With no zeros all flag signs positive form a supported row.

Only realized sign patterns are used when setting W to zero. A positive weight here is a coefficient in an inequality, not an observed frequency.

## 2. Move a sign from an empty position to a flag

At a zero position s change the output to flag i. In $g_i$ the difference between its value at $h_{i,s}=+1$ and at $-1$ is exactly unchanged by this relabeling. Every surviving monomial contains s and hence uses the identical exterior coefficient on both sides. This is an identity of single-color polynomials. We never require varying just one of three constrained signs in an actual experiment.

Whenever another positive zero at i remains, the difference at the relabeled flag vanishes by fact 1. Thus the value for nonempty $D_i$ is unchanged by adding another member. Connecting any two nonempty sets through their union shows it is constant there. Absorb those constants into C. For $|Z|\ge1$ we obtain

$$W=C_a+\sum_i {\bf1}_{D_i=\emptyset}F_{i,a}(B_i).$$

By fact 2, $C_a=0$ for at least two zeros. By fact 3, $F_{i,a}(\emptyset)=-C_a$ whenever at least one flag and at least one zero are present.

At the all-empty output let $L_i=F_{i,0^N}(\emptyset)$. Each is nonnegative by taking the same positive pair excluding i on every zero, so only i has no positive zero. A listener i contributes exactly this indicator at the all-empty output. Subtract the weighted listener kernels. Each individually saturates the inequality with e=1/2 and obeys the support equalities. The remainder is now signed but the linear identities survive, and its all-empty row is identically zero.

## 3. Descend from N zeros

For the remainder, if all rows with z+1 zeros vanish, the sign difference at each flag in a z-zero row vanishes. To see this, replace that flag by a zero and use the preceding difference identity. More explicitly the normal form in a vanishing row isolates each F by choosing exactly one positive pair type on all zeros. Thus each F there vanishes separately. There is no need to identify a derivative of an arbitrary extension off the physical sign set.

For $2\le z<N$ all the F values are therefore their default values zero. Descending to z=1 yields $F_i=-C_a$ independently of all flags. If the zero slot is mixed, precisely one color has no positive zero, so the remainder is zero. If uniform, all three have no positive zero and the remainder equals $-2C_a$. Denote it by $R_s(b)$ for the position s and exterior flags b. It is nonnegative since one can choose all exterior flag signs positive, making every listener contribution vanish in the original nonnegative row.

Subtract the corresponding one-exception kernels with weights $R_s(b)$. They obey the same saturation identities. Only the rows with no zeros remain. Every flag-sign difference there vanishes by changing the flag to a zero. The all-positive default row vanishes by fact 3, completing the decomposition. At the last step, for a single zero the function supported only on a uniform word decomposes as $(1-\sum_i h_i)/4$. Its constant and three first-degree coefficients are uniquely determined on the four allowed triples. This ensures the difference of the zero remainder is zero color by color.

Normalization sets $\sum L_i+\sum R_s(b)=1$. Empty occurrences give $e=\lambda/2+(1-\lambda)/(4N)$, which fixes $\lambda=\sum L_i$. No independence of the original positions is assumed.

## 4. Empty counts, marked subsets and settings

Under independent fair open inputs let K be the number of zeros. In a listener block the empties are independent fair bits. In a one-exception block K is Bernoulli with empty probability 1/4. Thus

$$G(u)=E[u^K]=\lambda[(1+u)/2]^N+(1-\lambda)(3+u)/4.$$

For **every** specified subset A with at least two positions, the probability they all return empty is $\lambda/2^{|A|}$. For a particular singleton s it is $\lambda/2+\sum_b R_s(b)/4$. If individual empty rates agree, all exceptional positions are equally probable. The distribution of K needs only the mean calibration. Per-slot complements do not affect these observables under fair open inputs. The full result applies to the middle plane, including both endpoints. It does not extend automatically to the outer planes. For example at N=2 and e=3/4 mix a listener block and all-empty equally, or use one listener slot and one always-empty slot in random order. Both score 1/3 on the upper outer plane while the pair probabilities are 5/8 and 1/2.

With independent uniform words 000 or 111 in every slot a listener is always empty, and an exceptional block has exactly one empty position. Therefore K is N with probability $\lambda$ and 1 otherwise. These words never enter the majority score. The [laboratory contrast](lab.md) uses that distinction.

## 5. Which quantities may still vary?

After also averaging over position and site permutations, spectator strings reduce to unordered multiplicities of at most three labels summing to N−1. Each orbit gives a vertex when $1-\lambda>0$, since the one-empty rows above recover its weight. At two slots the result is a point. At three there are two endpoints, equal and distinct spectator labels. A linear statistic of the reduced table is fixed exactly when its values at the endpoints agree. An arbitrary statistic is fixed exactly when constant on their connecting segment. In particular the chance that the two spectators agree conditional on a one-empty uniform block can run from zero to one.

[Exact Z3 tests](face.py) characterize the full reduced faces at e=1/8,1/4,3/8 for N=2,3. They build each endpoint, prove it feasible and rule out any reduced point outside the hull. See [coordinates](vertices.tsv) and [decisions](face.log). This does not enumerate raw kernels before complement averaging. The distinct geometries in LAW-0473 illustrate precisely why that qualification matters.
