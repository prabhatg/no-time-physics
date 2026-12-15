# A ruler for displaced events

**VERIFIED in flat 3+1 with supplied marks.** A finite array of timelike interval volumes fixes a spacelike invariant even when the events are displaced and asynchronous. In the tilted trial at diameter 40, the new ruler gave 1.58% relative RMS error on 32 shared records. Applying the centered LAW-0174 ruler outside its design gave 19.38%. The new measurement uses extra interval memberships.

## Recovering a signed invariant

**CONDITIONAL inputs.** Select a causally complete outer diamond and a spacelike pair $x,y$ inside. Supply eight marks $P_i$ in their common past and eight $Q_j$ in their common future inside the diamond. Exclude all marks from the counts. Supply dimension, order, a uniform Poisson intensity $\rho$, and the Minkowski calibration with signal speed one. The decoder receives counts with labels. It sees neither coordinates nor directions of the landmarks. It requires no within-set intervals and no preferred simultaneity for the pair.

**VERIFIED algebra.** Write $\eta=\mathrm{diag}(1,-1,-1,-1)$ and $D_{uv}=(u-v)^T\eta(u-v)$ for timelike intervals. The clock on any such interval uses $\widehat D=\sqrt{24n/(\pi\rho)}$ and $\widehat \tau=\sqrt{\widehat D}$ because the mean count is $\pi\rho D^2/24$. The outer clock estimates $T$ the same way. The fourth and square roots have finite-count bias. Let $H=I-\mathbf1\mathbf1^T/8$, $p=HP$, $q=HQ$ for row-coordinate matrices, and $\delta=x-y$ as a column. Row and column centering eliminates the unknown endpoint norms,

$$
K=-HD_{PQ}H/2=p\eta q^T,\qquad
a=-H(D_{Px}-D_{Py})/2=p\eta\delta,\qquad
b=-H(D_{xQ}-D_{yQ})^T/2=q\eta\delta.
$$

When both centered arrays span four dimensions, $K^+=q(q^Tq)^{-1}\eta(p^Tp)^{-1}p^T$ since the products in each order are the two orthogonal projectors. Hence

$$
b^TK^+a=\delta^T\eta\delta,\qquad d=\sqrt{-b^TK^+a}.
$$

The length is the magnitude of the spacelike interval. It equals a spatial separation in the pair's simultaneous frame. Relabeling either array independently preserves the contraction. The simulated geometry has a noiseless fourth-to-first singular ratio $(.08/.115)^2$. With counts, keep four singular values and reject frames by the [frozen rule](protocol.md).

**CONDITIONAL scaling.** For fixed shape bounded away from singularity, $n$ is of order $\rho T^4$, and the delta-method absolute SD of $\widehat D$ is $\sqrt{6/(\pi\rho)}$ to leading order. Dividing $K,a,b$ by $T^2$ yields perturbations of order $1/(\sqrt\rho T^2)$ in probability. The separated rank-four inverse is smooth, so the relative distance error has that order away from the light cone. This scaling does not estimate the covariance. Two overlapping intervals share exactly $\rho V_{\rm overlap}$ count covariance. The simulation shares every event across every readout in a trial.

## Frozen test

**VERIFIED finite sample.** At each $T$ there are 32 independent backgrounds, each with three paired tests. Cases 0 and 1 have $d/T=.12$, centered and displaced respectively. Case 2 has a time offset and $d/T=\sqrt{.012375}$. The comparator inverts $(1-u)^4(1+2u)/8$ for the common past-or-future fraction in the outer diamond, then multiplies by the same outer clock. All entries are relative RMS errors in percent. No frame rejections, invalid inversions or nonspacelike reconstructions occurred. All 96 clocks and 288 pairs remain in the denominators.

| T | Clock | New 0 | New 1 | New 2 | Centered rule 0 | Centered rule 1 | Centered rule 2 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 0.1491 | 5.3392 | 6.4443 | 5.6865 | 6.0262 | 10.0465 | 19.6770 |
| 30 | 0.0724 | 2.4632 | 3.2860 | 3.1233 | 3.1262 | 10.4242 | 20.6103 |
| 40 | 0.0464 | 1.4241 | 1.6354 | 1.5780 | 1.5187 | 9.3766 | 19.3770 |

**REFUTED as a general identification rule.** Timelike marked squared distances alone need not resolve a deficient frame. Put every anchor at $z=0$, choose $x=(0,4,0,3)$ and $y=(0,-4,0,\pm3)$ in units $T/100$. The two sign choices preserve each marked timelike squared interval and change $d/T$ from .08 to .10. This is a degeneracy of the matrix data in the continuum. Other statistics, including correlations of overlapping counts, may discriminate. Separately, scaling every coordinate by $\lambda>0$ and dividing $\rho$ by $\lambda^4$ preserves the entire law of the order and counts. Absolute lengths require calibration. The ratio $d/T$ survives. Two Z3 contradiction checks cover the reflection and rescaling.

**UNRESOLVED physical scope.** The simulator chooses a good frame using an embedding. Finding it from an unmarked record, curvature corrections, quantum record compatibility and any derivation of gravity remain open. A fundamental geometry with the same joint count law is observationally degenerate here.

**VERIFIED replay.** Use `bash replay.sh` with the parent dependencies. [test.log](test.log) also records signed bias, $d/T$ and missing-penalty errors. Each row of [raw.dat](raw.dat) gives $T$, zero-based trial, outer count, row-major counts for $P Q$ (8×8), $P$ to the six alternating pair marks (8×6), those marks to $Q$ (6×8), then three common counts. The independent seed and layout are in [protocol.md](protocol.md). The replay compares both output files byte for byte.
