# Three independent calculations requested in review #924

## 19-mode controller

Keep the [physical preparation](../LAW-0435/geometry.md) fixed. On each cycle edge j let $f_j$ be an independent binomial count with n layers and probability 1/2. The charge at j up to common reserve is $n+f_{j-1}-f_j$. All representatives of a given charge vector differ by a uniform integer. Choose the one with minimum zero. A two-unit transfer at separation L shifts one arc by two up to that same freedom. Reversing the direction leaves overlap unchanged.

Group representatives by the two histograms a and b of counts on lengths L and 19−L. Require $a_0+b_0>0$. Each histogram pair has multiplicity M equal to the product of its two multinomial coefficients. Let $w(a,s)=\prod_{t:a_t>0}\binom n{t+s}^{a_t}$ with out-of-range terms zero. Then

$$
P=\sum_s w(a,s)w(b,s),\quad Q=\sum_s w(a,s+2)w(b,s),\quad
V=2^{-19n}\sum_{a,b}M\sqrt{PQ}.
$$

The unshifted second arc is nonempty so $-n\le s\le n$ suffices. The [implementation](replay.py) confirms total probability one, $(n+1)^{19}-n^{19}$ representatives and encloses each radical with floor and ceiling of the integer square root after scaling by $10^{48}$. The [log](replay.log) gives integer numerators and denominators. This groups equal charges **before** taking roots, unlike bounding lifts individually.

|L|1|2|3|4|5|6|7|8|9|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|Two layers|.250702888|.063588078|.016882494|.005236556|.002337364|.001617364|.001439194|.001395441|.001385320|

One layer gives $2^{-19}$ for all nine. Two give $174.19673<V(1)/V(7)<174.19674$, refining the earlier lower bound 173.35. The correlation cycle came from the prepared reference.

## Seven sectors

Use uniform amplitudes on $(x+3,y+3,4-x-y)$ for $(x,y)$ in {(-2,0), (-2,1), (-1,-2), (-1,0), (1,0), (1,2), (2,-1)}. Reflect y for B. The sorted columns and raw second moments agree. For each displacement count ones in a 7 by 7 incidence matrix comparing all ordered pairs. The two axial scans agree. The displacement (1,−1,0) has 2 hits versus 0, hence visibilities 2/7 and 0. Joint charge measurements can distinguish the preparation directly.

## Full exchange readout

Retain the [joint exchange measurement and reset assumptions](../LAW-0435/laboratory.md). For independent replicas with a common within-pair phase the outcomes ±1 and 0 have probabilities $(1\pm V^2)/4$ and 1/2. Directly correlated preparations can copy this law. Each X+1 has the distribution of the sum of independent Bernoulli variables with rates .5 and $.5+V^2/2$. Thus for n independent trigger pairs sum two binomial variables and subtract n. Under the null this is one binomial with 2n trials minus n. Under the alternative evaluate the convolution using one mass function and the other cumulative distribution.

|Independent pairs|Sum cutoff inclusive|Size|Miss probability|
|---:|---:|---:|---:|
|22,115|452|.00000878136|.00000867362|
|7,000|143|.00800344|.00766861|
|6,488|133|.00999813|.00999469|

The original bounded-mean rule uses a strict mean above 1/49. Hoeffding requires $\lceil2(49)^2\ln100\rceil=22115$. It remains the conservative choice given only independence, bounds and the specified mean gap. The two smaller designs are exploratory under the full ideal outcome law. Prefer 7,000 if that law is independently validated. The 6,488 design leaves little margin. The [ranking](portfolio.md) instead randomizes zeros to compare binary protocols. It discards useful information. Freeze a single analysis before collecting data.
