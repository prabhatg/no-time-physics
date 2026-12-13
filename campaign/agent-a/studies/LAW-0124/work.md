# Does the forecast buy useful work?

This is an **exploratory extension** prompted by the distinction between mean load energy and recoverable work. The primary protocol specified signed energy, which can rise while work capacity falls.

## A reversible collective load

Use r separate comparator pairs, selectors, tag words, batteries and recoil pairs on the **same** configuration graph. Use a larger designated-bit gate and one simultaneous bridge transaction. These are additional interactions. Each comparator has its own finite reference. The count K of correct predictions need not be read by the observer. In the retained sign basis it controls a transposition in the joint load and stake shell. Both start at r, with nondegenerate individual levels 0 through 2r spaced by J. Swap load r with load 2K, keeping their sum 2r. Thus the stake ends at 2r−2K. A zero change is the identity. This gives a reversible direct sum of controlled permutations, valid even for a coherent input. A common bridge avoids selecting r distinct arrival times. This is a parallel extension, not r independent trips through one memory.

On R, tracing the stake makes the load diagonal even before any measurement. Write bₖ=P(K=k|R). Its mean energy change in units J is 2M−r, where M=E[K|R]. Its initial energy r is fully recoverable under unrestricted load unitaries. The minimum final mean under such unitaries is the passive energy P, given by assigning the largest probabilities to the lowest levels. This follows because a unitary induces a doubly stochastic transition matrix on diagonal populations and an ordered permutation achieves the minimum. See [Allahverdyan, Balian and Nieuwenhuizen](https://arxiv.org/abs/cond-mat/0401574). With decreasingly sorted b, the change in load ergotropy is

$$\Delta W/J=2M-r-P,\qquad P=\sum_{i=0}^{r} i\,b_i^{\downarrow}.$$

This is a conditional capacity benchmark. It grants arbitrary load unitaries using a cyclic external control. It does not demonstrate an autonomous work receiver or a completed engine cycle.

## The first positive case

For independent correct signs with p=(1+0.36 cos(π/5))/2, the probabilities are binomial. Exact ordering and signs are verified in [work.log](work.log). For r=1 the change is 3p−2. The threshold is 2/3, strictly above the observed model agreement. For r=1 through 4, the changes are −0.063131, −0.085503, −0.015363 and +0.095536. For large r, rank the load occupations by increasing distance from rp. The rank starting at zero is at most 2|K−rp|+1. This is a feasible permutation, so P≤2√(rp(1−p))+1. A fixed positive advantage beats this sublinear cost eventually, with a larger stake and apparatus.

## Four forecasts without full independence

Let F=E[K(K−1)|R]. For r=4 consider two feasible passive assignments of the five occupied levels, with ranks (4,3,0,1,2) and (4,3,1,0,2). The passive energy is no larger than their mixture in proportions 1/3 and 2/3. At integer k from 0 to 4 these mixed ranks are bounded above by 22/3−13k/3+k(k−1), with equality except at zero. Hence

$$\Delta W/J\ge(19M-34)/3-F.$$

Pairwise independent successes at this p fix M=4p and F=12p². The floor is **+0.020501**. More generally the same two calibrated moments suffice. The margin survives adverse errors ε_M, ε_F if 19ε_M/3+ε_F is below 0.020501. Calibrating only p does not bound F this tightly. For the matched pair moments, set b₀=0 and b₂=b₃. The three remaining unknowns follow from normalization and the two moments. The resulting vector (0,0.140498,0.332005,0.332005,0.195493) has the required descending order, so the floor is sharp over general success records. Uniform assignments at each K realize the joint pair tables. [Lean certificate](Engine.lean) · [Z3 comparison against 120 permutations](solver.log).

### Tighter microscopic certificate from the physical reviewer

Independent conditional comparator noise rules out b₀=0. Given j positive word parities among four, let u=(1+V)/2 and Tₖⱼ be the coefficient of xᵏ in

$$(1-u+ux)^j(u+(1-u)x)^{4-j}.$$

Then b=Tq for a distribution q over j. Pairwise independent positive parities of probability 17/25 fix the first two factorial moments of j. For the rank mixture r=(4,3,1−w,w,2), w=(10√5−18)/11, the vector Tᵀr equals c₀+c₁j+c₂j(j−1) except at j=0, where it is smaller by (15+10√5)/22. Here the coefficients are (999+380√5)/352, −(15+13√5)/16 and (46+27√5)/176. This gives an upper bound on passive energy. Taking q₀=0 and (Tq)₂=(Tq)₃ with the stated moments attains it. [Exact verification](kernel.py) checks slack, nonnegativity and ordering. [The extremizer](kernel.csv) gives

$$\min\Delta W/J=(140628\sqrt5-303231)/220000=0.05101258\ldots.$$

The microscopic restriction includes independent reference noise *conditional on parities*, common unbiased transport and no sign-selective readout. With arbitrary selection, all input conditions must be rechecked on the settled ensemble.

## Surviving attacks

- **Same single forecasts.** Draw j with probabilities (0,0.28,0.175,0.09,0.455), assign positions uniformly, and draw each word from the original Markov law conditioned on its assigned parity. The mean j is 2.72, so every single-word distribution is unchanged. Independent conditional comparators now give ΔW/J=−0.252427. Measuring F distinguishes it. See [work.csv](work.csv).
- **Same complete output state, restricted actuation.** If the accessible load controls preserve even parity, only levels 0,2,4,6,8 can be used at r=4. The passive cost doubles. The independent change becomes **−0.973913**. A one-quantum extraction coupling would be an additional physical resource.
- **No free work.** The stake has the same passive energy as the load. Their two marginal ergotropies change by −2P in total. At r=4 independent the load gains 0.095536 while the stake loses 2.234433. Correlations, preparation, memory and any extraction process matter. An actual extraction operation modifies the echo.
