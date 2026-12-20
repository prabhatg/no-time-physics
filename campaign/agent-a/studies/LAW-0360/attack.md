# Which exchange signature can a passive wave network copy?

[Design](attackplan.md) · [Independent evaluator](attack.py) · [Checks and power](attack.log)

I received the predicted two-addition formula without the target scores. The numerical evaluator creates each fermion separately on signed bit strings. It agrees with the formula for all 200 complex three-by-three tests. The discriminator below asks for additional coherent preparations. Its conclusion depends on the complexity of the final detector as much as on the source.

## Restricted passive rival and a finite witness

Restrict each constituent to two orthogonal modes of equal energy. Prepare one normalized pair mode A and then B, with complex two-by-two entries, resetting before each trial. Assume addition without intermediate which-mode information. In the weak limit the measured rate divided by a common preparation factor is the squared norm after both additions. A source creating two distinguishable fermions of opposite charges per addition has only one fully occupied final state. Up to its overall sign the transition amplitude is

$$
 A_{00}B_{11}+A_{11}B_{00}-A_{01}B_{10}-A_{10}B_{01}
 =\mathrm{vec}(A)^t(\epsilon\otimes\epsilon)\mathrm{vec}(B),\qquad
 \epsilon=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$

Use row-major vectorization. In the alternative, each input is an elementary four-mode excitation. Preserve its single-input calibration, allow arbitrary fixed linear mixing, and count coincidences with a product analyzer. For separate input paths the amplitude to two detected modes is a product of two linear forms, plus a second product for swapped assignments when indistinguishable. Thus its bilinear coefficient K has rank at most two. The same bound covers classical wave intensity products with one factor from each source, as well as fixed mixtures of such readings. Even allow arbitrary rank-two coefficients without imposing network unitarity. Permit positive sums over unresolved detections and randomizations independent of settings. This argument concerns the isolated cross response to one excitation per input. Same-input coincidences, feedback, coherent pooling of detector amplitudes, settings accessible to the electronics and nonlinear readout require separate treatment. Every rival can store the actual four calibrated amplitudes as a single ordinary excitation before this test.

Use the same apparatus in three randomized groups. Write a product input as $uv^t$.

* M averages over independent uniform computational basis choices for both factors of A and B, giving 16 settings.
* R uses $A=uv^t,B=uw^t$, with u uniform over the six eigenvectors of the Pauli matrices, and v,w independent uniform computational basis states. This gives 24 settings.
* C transposes both inputs in R, giving 24 settings with a common second factor.

For each amplitude tensor $K_{ij,kl}$ let $P_r$ symmetrize indices i,k and $P_c$ symmetrize j,l. With the squared Frobenius norm, direct summation gives
$$
 16M=\|K\|^2,\quad 12R=\|P_r K\|^2,\quad 12C=\|P_c K\|^2.
$$
Indeed averaging $uu^\dagger\otimes uu^\dagger$ over the six vectors gives the symmetric projector divided by three. Expand each eigenprojector as $(I\pm\sigma_i)/2$ and use the swap operator $(I\otimes I+\sum_i\sigma_i\otimes\sigma_i)/2$. Each unshared input contributes another factor of one half.

The common kernel of the commuting symmetrizers is the one-dimensional span of $D=\epsilon\otimes\epsilon$. Its normalized generator D/2 has four singular values 1/2. The projection of any rank-two K on that direction has squared norm at most $\|K\|^2/2$. To see this, project D/2 onto the column space of K before applying Cauchy–Schwarz. This retains at most two orthogonal columns' worth of its squared norm. Every other simultaneous eigenspace is counted at least once by the two symmetrizers. Therefore
$$
 \boxed{M\le \tfrac32(R+C)} .
$$
This survives all the allowed positive sums. Equality holds in the enlarged rank-two class at $K=\epsilon\otimes|0\rangle\langle1|$. With fermion addition, $M=.25$ and $R=C=0$. The same ideal zeros also exclude mixtures of rank-three amplitudes with a nonzero M, by the same projection argument with 3/4 in place of 1/2. The [code](attack.py) checks the identities on 256 additional complex examples.

## A fixed-size test with a resource price

Randomize the group independently per start with probabilities $(1/4,3/8,3/8)$ and draw uniformly within it. Count a success in M as positive, a success in either control as negative, and otherwise zero. Include every start, with no postselection. The unconditional probabilities $p_+,p_-$ satisfy $p_+\le p_-$ under the restricted rival if group probabilities share a common scale. At illustrative scale .04 the fermion alternative gives $.0025,0$. A calibrated uniform bound on departures from the weak limit, including detector backgrounds and differential acceptance, is essential.

With independent identically distributed trials and no offsets, reject if there are at least five hits and all are positive. Conditional on the number of hits, size is at most $2^{-5}$. At 2,688 starts the alternative gives power .80025. With unknown offsets bounded by .00025 in each group's absolute success probability, the rival gives $p_+-p_-\le.00025$, and the signal gives $p_+-p_-\ge.00225$. A signed mean cut .00125 has both errors at most .05 by Hoeffding with 5,991,465 starts.

**Exploratory improvement after seeing the loose bound.** At 10,000 starts reject if the positive count is at least 17 and the negative count at most 3. Under the rival either $p_-\ge.0008$ or $p_+\le.00105$. In either case the corresponding binomial tail bounds the joint rejection probability, giving size at most .04233. Under the signal $p_+\ge.0024375$, $p_-\le.0001875$. Subtract both worst failure tails from one to obtain power at least .83059. This does not assume independent positive and negative counts within a start. The offset allowance, full trial independence and fixed source calibration are hypotheses. These figures are planning probabilities, with no measured efficiency claim.

## Constituent identification still fails

A coherent joint detector projecting distinguishable elementary inputs onto the normalized vector with coefficient D/2 gives the same rate as the fermion formula times 1/4 for **every** A,B. At the .04 target scale, accepting 16% of those joint detections suffices. This implementation spends a rank-four entangled analyzer. Its single-input sector can implement exactly the stipulated identity, with no alteration of the calibration. The product detection restriction matters.

Even a larger hierarchy does not uniquely identify microscopic fermions. Build a neutral register with basis indexed by same-size subsets I,J of the two mode lists. On adding label i,j, reject occupied labels and otherwise insert into each sorted list with the two signs from insertion permutations. A fixed phase per ladder step absorbs the sign from crossing the two lists. Couple this register linearly to the source coefficients and include the adjoint for reversible dynamics. Its matrices on the reachable subspace are unitarily equivalent to the pair operators, so every pair-only experiment has the same probabilities. Assign energy n times the supplied gap at occupation n. A resonant source can supply that energy and remain neutral. This rival needs a large internal state space and designed transition amplitudes. Independent spatial access to individual charged currents is outside the equivalence.

To break a truncation of that rival at two, use three additions with the same A. For squared Schmidt coefficients $\lambda_i$, direct expansion gives $(n!)^2 e_n(\lambda)$ for n additions because each occupied subset appears in all n! orders with equal sign. The spectra $(1/2,1/2,0)$ and $(2/3,1/6,1/6)$ both yield second strength one but third strengths 0 and 2/3. Full one-pair tomography already distinguishes these spectra. The equal-calibration attack compares the second source to a register **with the same A**, keeping every transition through two but removing the third. Both pass all one- and two-addition tests, then differ by 2/3. Restoring the third step defeats this discriminator again. Neither an absolute clock nor a length or universal coupling follows from these occupation statistics.
