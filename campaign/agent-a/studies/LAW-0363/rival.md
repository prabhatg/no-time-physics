# Exact obstruction after contact calibration

[Prospective plan](rivalplan.md) · [Exact integer and rational evaluation](rival.py) · [Results](rival.log) · [Earlier path study](../LAW-0361/links.md)

This independent mathematical challenge had the equations, primary continuum target and previous files listed in the plan. It used a separate evaluator with no primary scores. The rank-three construction was the first test. The stronger examples and extra calibrations below were found during enumeration.

## Calibration and target

Normalize away the supplied prefactor of the 3+1 layer operator. For $e=(\ell/L)^4$ in $(0,1]$ set $D=I-T$ and
$$
 T_{xy}=e f_{n(x,y)},\qquad
 f_n=\sum_{j=0}^{\min(n,3)} {n\choose j}e^j(1-e)^{n-j}c_j,
 \qquad c=(1,-9,16,-8)
$$
for $y\prec x$ and zero otherwise. Here n counts the open interval. Let A denote link adjacency in the same orientation. Read only bottom-to-top entries in one interval. The basic records are its interior count N and all powers of A, with arbitrarily accurate signed probes. This grants more than a single propagator reading. Any regular scalar function of A, allowing a contact and arbitrary coefficients depending on N and e, gives identical responses when all these records coincide. This follows by nilpotence. The target is the corresponding entry of
$$
 G=D^{-1}=I+T+T^2+\cdots+T^{N+1}.
$$
A unit bottom source and no incoming data fix the response. The physical inverse multiplies G by $\sqrt6 L^2/4$. Full observation of A as a matrix would recover the order by transitive closure, hence also G. The obstruction concerns an analytic path prescription or a reader with the specified tip records.

## Degree witness

Put n lower events, labelled a,b,c or a,b,c,d, between the bottom and three upper events. Each level is an antichain. In order, the three upper events have the following lower past sets. The top sees every event.

|n|First interval|Second interval|Difference of G, first minus second|
|---:|---|---|---|
|3|a, abc, c|a, ab, bc|$e^4(35-84e)$|
|4|a, abcd, d|a, abc, cd|$e^4(70-252e+165e^2)$|

The only nonzero tip link power is $A^3=n+2$. If $r_i,s_j$ are upper and lower degrees, respectively,
$$
 G_{\rm top,bottom}=e f_{n+3}+e^2\left(\sum_i f_{r_i}+\sum_j f_{s_j}\right)+e^3(n+2).
$$
This follows by listing the one, two and three step chains. The lower degree multisets agree within each pair. Thus DA agrees. The difference in G equals −e times the difference in AD. Reversing the two operations can repair this particular test. The first gap vanishes at $5/12$ where the second bracket is $-305/48$.

## Stronger challenge with identical N and both operation orders

Use N=7. Sort interior points by null coordinate u and list their ranks in v. Tip coordinates are (0,0) and (8,8), and permutation p means points $(j,p_j)$ for $j=1,\ldots,7$. Causal order is simultaneous increase in both coordinates. These finite orders also occur in 3+1 Minkowski space. Embed on one spatial line and thicken slightly in the transverse directions. All inequalities are strict and persist on sufficiently small open neighborhoods. The statement is one of support. The 1+1 probabilities used below do not carry over.

Each row matches **every** tip power of A, DA, AD, T and $T^2$ at every e. The displayed numeric columns are for e=1.

|Permutations compared|Nonzero link powers|DA, AD, T²|G values|G difference at general e|
|---|---|---|---|---|
|1235476 and 1243576|$A^6=4$|0, 0, −256|2940 and −2304|$38 e^6(285e^2-140e-7)$|
|2467315 and 2635714|$A^3=1,A^4=2,A^5=1$|9, 8, −8|216 and 167|$7 e^5(12e-5)$|

The script verifies each equality at $e=1/q$ for q from 1 to 9 by exact arithmetic. These checks are exhaustive as polynomial identities. A chain with k edges visits k−1 interior vertices, its open intervals are disjoint, and the degree of each T factor is at most one plus its open count. Thus every displayed tip polynomial has degree at most N+1=8. A degree-eight difference with nine distinct roots vanishes identically.

For the first pair the quadratic bracket at $e=5/12$ is $-761/48$. There is no common positive root. More strongly, write M for the larger absolute gap. The identity
$$
 285e^2-140e-7=-761/48+(12e-5)(285e-85/4)/12
$$
gives
$$
 761/48\le \frac{M}{e^6}\left(\frac1{38}+\frac{1055}{336}\right).
$$
Hence $M\ge (101213/20213)e^6>5e^6$. Every deterministic prediction based on those records incurs absolute error greater than $2.5 e^6$ on at least one interval. This holds even if the reader can scan the calibration observables over all retentions before choosing a common target e. At e=1 the first pair alone forces error at least 2622, including the possibility of opposite signs. The bound concerns exact normalized finite responses. It does not establish a nonvanishing continuum bias.

## Ensemble costs and a further challenge

Condition a homogeneous 1+1 Poisson diamond on exactly N interior marks. Uniform independent null coordinates give equiprobable rank permutations. This is a combinatorial reference using **four-dimensional** layer weights. It is not a physical 1+1 wave equation. Enumerate all 720 and 5,040 permutations including all zero readings. Given records, a least-squares predictor uses the conditional mean. In a group of size m the summed squared error is $\sum G_i^2-(\sum G_i)^2/m$. Summing over groups and dividing by N! gives the minimum mean squared error. The table shows its square root.

|N|e|Link powers|Add DA|Add DA and AD|Also add T²|Also add T³|
|---:|---:|---:|---:|---:|---:|---:|
|6|1|146.63|137.75|110.49|0|0|
|7|1|263.91|258.02|241.33|142.95|0|
|6|1/16|.000552|.000324|.0000200|0|0|
|7|1/16|.000972|.000593|.0000966|.00000104|0|

A third application of T closes the ambiguity on these grids only. For the first pair above, the $T^3$ gap is $2 e^6(5945e^2-2660e-133)$. At its positive root between .49 and .50 this extra calibration agrees while the $T^4$ gap is $-1060e^8$, exactly the remaining inverse difference. One more intermediate transfer distinguishes these two. Each such operation needs a signed amplitude relay at every relevant event and shared access to the same order. Unknown gain and finite resolution increase the information cost. At small e the calibration must resolve tiny differences.

Align matrices by increasing u rank, which is extra input solely for this comparison. At N=7 and e=1 the actual mean DA entry is −53/140, while the product of means gives −1/105. The mean inverse is −713/72 and the inverse of the mean is +67681/4032. At e=1/16 even the sign of DA differs between the two averaging rules. This fixed-count, label-aligned comparison does not contradict unconditioned Poisson convolution identities for consecutive disjoint intervals.

The finite counterexamples do not use durations or lengths beyond supplied normalization and the reference ensemble. They imply no gravitational field equation, quantum positivity or extensive continuum instability. An equal-record fundamental metric remains admissible.
