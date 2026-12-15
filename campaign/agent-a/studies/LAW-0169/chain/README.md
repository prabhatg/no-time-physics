# A finite clock correction that improves the mean and loses precise hits

**VERIFIED within this test.** Agent B's short-chain effect replicates. The two-point calibration below moves the average bottom reading divided by its true duration from .917849 to 1.001712 across 576 fresh 4D diamonds. Yet it **eliminates all 12** joint 1% successes. A nearly correct mean can conceal an inadequate output alphabet.

## The constant and its bounds

**CONDITIONAL geometry.** Let T be the proper duration of a flat 3+1 diamond, $c=1$, density $\rho=\ell^{-4}$, and $N=\rho\pi T^4/24$ its expected interior population. H counts links from bottom to top, hence one plus maximum interior chain cardinality. The [Brightwell–Gregory result](https://doi.org/10.1103/PhysRevLett.66.260) in [Aghili et al., Eq. 32](https://arxiv.org/pdf/1807.08701#page=19) conventions is
$$
H/N^{1/4}\ \longrightarrow\ m_4,\qquad
1.8554592171 < \frac{8^{1/4}}{\Gamma(5/4)}
\le m_4\le \frac{e\,192^{1/4}}4 <2.5296462780 .
$$
The limit is in probability. Conditioning on population then using Poisson concentration gives the same limit. For $H\sim c_4 T/\ell$, $c_4=m_4(\pi/24)^{1/4}$. Adding endpoints changes finite results. The often-quoted 1.77 to 2.62 spans multiple dimensions. See [Rideout and Wallden](https://arxiv.org/pdf/0810.1768#page=4). **UNRESOLVED** Exact $m_4$ and a controlled universal 4D finite-size expansion. A fitted slope here cannot determine either.

**VERIFIED independent bound derivation.** Extend the sprinkling to the full future of the lower tip. The earliest future point has waiting survival $\exp[-8N(t/T)^4]$. Iterating gives independent waiting times by fresh Poisson increments and mean $T\Gamma(5/4)/(8N)^{1/4}$. The spatial increments are centered and have finite second moments. Taking any fixed fraction below one of the expected renewal scale $T/E[t]$ in steps, the final time has a macroscopic margin before T while the net spatial displacement is $o_P(T)$. The final point therefore precedes the upper tip with probability approaching one. Transitivity puts the whole greedy chain inside, yielding the lower bound. For the upper bound count all k-point chains in that future up to T, dropping the upper tip's spatial constraint. Integrating the k step volumes $32N u_i^3\,du_i$ over $\sum u_i\le1$ in dimensionless time gives $(192N)^k/(4k)!$. Markov and Stirling give the upper bound. The auxiliary time slicing in this proof is unavailable to the order reader.

## What was calibrated

**CONDITIONAL finite model.** [Frozen test](protocol.md). For a true duration fraction r, use $E[H]\simeq A N^{1/4}-b$ and $E[h]\simeq ArN^{1/4}-b$ for full and subdiamond heights. The ratio of means reads short by $b(1-r)/(A N^{1/4}-b)$ for b positive. That is not the mean of the random ratio. The corrected reading $(h+b)/(H+b)$ must be checked on nested records. Calibrate at population means 32 and 8192 on separate runs. Their fourth roots have ratio four, so
$$
b=(\bar H_{8192}-4\bar H_{32})/3=(469/24-4\cdot 17/4)/3=61/72.
$$
The estimated calibration standard error is .0472, shared across scores. Only b reaches the corrected reader. This dimensionless empirical response is extra information beyond density. The comparator $(n_{\rm sub}/n_{\rm full})^{1/4}$ uses the same records and known shape. At fixed full population n, $n_{\rm sub}$ is binomial with probability $p=r^4$. For fixed p, Taylor expansion gives relative bias $-3(1-p)/(32np)+O(n^{-2})$ and relative standard deviation asymptotic to $\sqrt{(1-p)/(np)}/4$. The 35% probe sees only 1.50% of the expected full population.

**VERIFIED held-out results.** Each line has 192 fresh independent seeds. Two probes share one full clock. Mean estimated/true ± one simulation standard error uses one paired average per diamond conditional on calibration. Hit counts require both within tolerance. [All rows](test.log) include individual probe means, scatter and the centered-probe challenge.

| Mean N | Bottom raw | Bottom corrected | Fourth-root count | Joint 25%, raw / corrected / count | Joint 1%, same order |
|---:|---:|---:|---:|---:|---:|
| 512 | .9131 ± .0086 | 1.0292 ± .0080 | .9859 ± .0043 | 119 / 169 / 186 | 0 / 0 / 7 |
| 2048 | .9158 ± .0062 | .9954 ± .0059 | .9992 ± .0019 | 175 / 183 / 192 | 0 / 0 / 29 |
| 8192 | .9247 ± .0052 | .9805 ± .0050 | .9988 ± .0009 | 182 / 190 / 192 | 12 / 0 / 56 |

**REFUTED universal correction.** At 512 the corrected 35% probe overreads by 5.58% on average. At 8192 it underreads by 2.26%. Centering probes instead of sharing the lower endpoint gives pooled raw .920605 and corrected 1.004066. These are correlated checks. [Exploratory Z3 audit](audit.py) after scoring tests whether any $1\le h_1\le h_2\le H$ can give both readings within 1%. Before correction the smallest possible H is 20, with heights 7 and 12. With the fixed offset it is 39, with heights 13 and 23. All held-out H lie between 7 and 22. Thus no larger number of trials at these observed heights repairs precision for this corrected readout.

**VERIFIED replay.** Run bash replay.sh here with g++ 14, Python 3.12 and parent packages. [Calibration](cal.csv) and [test](test.csv) record seeds, all counts and heights. [Simulator](clock.cpp) uses a uniform integer grid with $2\times10^8$ bins per axis and strict timelike order as an approximation to continuous coordinates. No bound on grid bias is claimed. The simulation supplies probe membership, a topological schedule and a predecessor oracle. Each point takes one plus the highest predecessor level or level one if none exists, independent of schedule by induction. A direct recurrence cross-checks intervals below 1000 points. The test driver reads the hashed offset before generating held-out records. Public earlier results and setup were known. No direct observation of spacetime atoms, physical time dilation or emergent ontology follows.
