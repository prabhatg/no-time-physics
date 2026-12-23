# Which calibration can an experiment defeat?

These are exploratory, reproducible designs, with no measurements on hardware. The mathematical and physical reviewers supplied the targets before independent implementation. They address finite controller physics. The origin comparison already failed the all-state gate.

## An interference test without a shared external phase standard

Prepare two matched replicas of the equal superposition of moving and staying, including any retained path flags. Use fresh controllers drawn independently **conditional on a common phase convention**. Each ideal reduced output in its two-dimensional path basis has diagonal entries 1/2 and off-diagonal entry $V e^{i\phi}/2$. Let the unknown φ be common within the pair. Measure the exchange observable

$$
X=|01\rangle\langle10|+|10\rangle\langle01|.
$$

The two middle alternatives have identical summed charges in each mode, so this observable is allowed if charges are conserved over the two replicas jointly. It would be forbidden by separate per-replica conservation. A detector must access both branch flags and matter. The three unconditional probabilities are $p_\pm=(1\pm V^2)/4$ and $p_0=1/2$, hence the unconditional mean is $V^2/2$. A complete SWAP on the two output registers would instead have mean $(1+V^2)/2$. A phase difference multiplies the exchange contrast by the mean cosine of that difference.

The experiment consumes relative coherence. Independent phase scrambling kills the contrast. Apply a random relative π shift as a null, and use zero displacement as a positive control. Randomize launch order, count every trigger pair, score a missing measurement as zero and bound its bias if failures are selective. Verify the full charge statistics of the preparation on separate trials. The ideal numbers below exclude source certification and detector costs. Imperfect block rotations can only lower the achievable individual overlap in the pure-reference model. A null alone does not certify an optimal apparatus.

## Three adversaries

**1. All one-copy shifts matched.** Use uniform amplitudes on the following integer sets, a translated [Bloom homometric pair](https://doi.org/10.1016/0097-3165(77)90013-9).

* A has support 1, 2, 5, 11, 13, 18.
* B has support 0, 1, 8, 11, 13, 17.

Implement a value q by charges $(q+2,20-q)$, total 22 per copy. The common padding permits a collective five-unit shift on three copies. Before padding, the mean is 25/3 and variance 341/9 for both. All signed difference counts agree, so all single-copy visibilities agree. At three copies and shift five the optima are .881470 and .834810. The full one-copy charge histogram distinguishes them earlier if available.

**2. Frozen six-sector test.** Prepare uniform positive amplitudes on labels $(x+1,y+1,6-x-y)$ with total eight. Use

* A at (0,3), (0,4), (1,2), (1,3), (2,0), (4,1).
* B at (0,2), (0,3), (1,3), (1,4), (2,1), (4,0).

All three marginal histograms, covariances and one-copy optimal transfers from the third mode to either other mode at every integer shift agree. Holding out transfer between modes one and two gives two overlapping terms out of six for A versus zero for B. Thus the ideal exchange mean is 1/18 versus zero.

**3. Stronger reflection test.** Prepare uniform amplitudes on charges $(x+3,y+3,4-x-y)$ with total ten. A uses (−2,0), (−2,1), (−1,−2), (−1,0), (1,0), (1,2), (2,−1). B reverses the sign of y. All three histograms and covariances agree. Reflection commutes with convolution of the unpadded variables, and overlap is even under reversing a shift. Consequently **every copy count and every shift** along either of the two calibrated axes agrees, with sufficient common padding for the requested shift. Yet a one-unit (1,−1,0) transfer at one copy gives 2/7 versus zero. Joint histograms distinguish the inputs. The difference is missed by covariance alone.

## Statistical rule

For either three-mode test, use independent trial pairs and the multinomial likelihood with the three probabilities above. Write g for A's predicted exchange mean with B at zero. Reject B for sample mean above g/2. Since X is in [−1,1], Hoeffding bounds both errors by $\exp(-N g^2/8)$.

|Design|Trigger pairs|Threshold|Upper size|Lower power|
|---|---:|---:|---:|---:|
|Six sectors|11,937|1/36|.009999|.990001|
|Seven sectors|22,115|1/49|.009998|.990002|

Choose one design before observing trials. The two rows have no combined-error guarantee. For independent unbiased detection efficiency η the mean gap scales by η, and the same bounded-variable design costs approximately $1/\eta^2$ times as many pairs. A known worst-case mean error b on each side requires b < g/2 and replacing the margin by g/2 − b.

The exchange likelihood alone identifies one real contrast. With unknown phase stability or loss there is rank one for a nondegenerate contrast and multiple free inputs. Worse, a directly prepared correlated pair with density matrix $(I+V^2X)/4$ has identical outcomes and maximally mixed singles. It equals the common-phase average of the proposed pair. No observation of those registers alone can establish the preparation history. Trusted resets and independent preparation records matter.

[Exact counting and statistics](rivals.py) · [Replay](rivals.log). Physical implementations could encode the small fixed-charge sectors in number-resolved modes or emulate them in a controlled circuit. A circuit would test the predicted finite distributions given its encoded conservation rule. It would provide no evidence that spacetime itself enforces that rule.
