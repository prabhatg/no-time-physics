# What must be calibrated to beat a blind actuator?

The task needs a strict majority of r=2h correct predictions. Let Q be the probability of that condition in the input state, before any carrier selection. In the independent calibration p=(1+0.36 cos(π/5))/2=0.64562305899. Then

$$Q_{copy}=\sum_{k=h+1}^r {r\choose k}p^k(1-p)^{r-k},
\qquad Q_{blind}=\tfrac12(1-2^{-r}{r\choose h}).$$

The second expression assumes independent fair target signs for a fixed policy or independent fair actuator randomization. Pair calibration of the forecasts alone does not imply the former. Both policies face the same hardware, surplus threshold and initial resources. The comparator uses a correlated calibrated sign and the controls ignore it. A policy allowed to spend initial principal unconditionally can bypass prediction and is outside the comparison.

## The four-forecast counterexample

Four independent successes give Q=4p³−3p⁴=0.5552184214. However, match only every pair of success indicators to the product law. Let M=E K=4p and S=E[K(K−1)]=12p². On k=0,…,4 the indicator of k≥3 is bounded below by k(k−2)/8. Therefore Q≥(S−M)/8=0.30243217195. The floor is sharp. Put masses 0.011186054, 0.686381774 and 0.302432172 at 0,2,4 respectively, using the exact moments to set the unrounded masses. Assign successes uniformly conditional on K. Choose independent fair B bits, independent of the assignments, and take A=B on success and −B otherwise. Every pair of complete sign records has the product table. The blind reference still has Q=5/16. Copying **loses**. The [solver witness](witnesses.csv) is an alternative source of comparison records. It does not preserve the independent comparator-noise model.

## A microscopic lower bound

Instead suppose each tag word separately has its original Markov law, allowing any correlation between words. Keep conditional comparison noise independent, with u=(1+V)/2 at positive word parity and 1−u at negative parity. Given j positive parities, denote by tⱼ the sum of the degree-three and degree-four coefficients of

$$(1-u+ux)^j (u+(1-u)x)^{4-j}.$$

The line t₂+(j−2)(t₄−t₂)/2 lies below all five values. The slacks in order are (3+√5)/8, (41+13√5)/256, 0, (25+13√5)/256, 0. Since E j=2.72, the sharp floor is

$$Q\ge (16t_2+9t_4)/25=(4315+583\sqrt5)/12800=0.4389552837.$$

Draw j=2 or 4 with probabilities .64 and .36, choose the positions uniformly, and draw each word from its original conditional law at the assigned parity. This attains equality. The target bits remain fair and independent under the assumed separate references. This calculation and the unrestricted four-sign attack were known checks from mathematical review before freezing.

## A guarantee for every larger even number

Under pairwise independent successes with the specified p, write W=rp(1−p) and D=rp−h. On failure the centered count X=K−rp obeys (X−b)²≥(D+b)² for b≥0. Take b=W/D and average to get Q≥D²/(W+D²). At r=6 this gives 0.357375 versus blind 0.34375. At 8 and 10 it also beats the fair blind result. At 12 it exceeds 1/2 and increases thereafter. Thus **every even r≥6** wins under these moment and control assumptions. Two already wins, but four breaks the run. See [exact small checks](bounds.log). With correlation errors use the measured variance upper bound in place of W. A positive margin requires W_actual < D²(1−Q_blind)/Q_blind. Shared calibration errors cannot be averaged away.

The much sharper [finite minima](counts.csv) use a three-point distribution. For a=⌊rp+W/D⌋<r use support h,a,a+1. The indicator dominates

$$1-\frac{(K-a)(K-a-1)}{(h-a)(h-a-1)}.$$

It is exact at all three support points. For a≥r use 0,h,r with minorant K(K−h)/[r(r−h)]. At support i with the other points j,k, the required mass is [W+(rp−j)(rp−k)]/[(i−j)(i−k)]. Nonnegativity, normalization, both moments and every pointwise inequality are checked for the 35 sizes. Drawing uniform placements turns these count laws into the required pair tables. Small cases use exact algebraic signs. The large count evaluations use 80-digit arithmetic. For r=1024 the sharp minimum is 0.9895830080 versus blind 0.4875360971. These calculations avoid enumerating 2^4096 tag words. The devices and spatial resources still grow with r.
