# Independent sign check and a hidden-label ambiguity

[Protocol](protocol.md) · [Even-sector evaluator](confirm.py) · [Numerical record](confirm.log)

I received the frozen path probabilities, masses, candidate mechanism and desired tests. I used the inherited transverse endpoint convention and no new study scores or other LAW-0360 source files. The check below uses a reduced even-power series. It gives a uniform sign certificate for a specified number of labels and a quantitative correction when the number is unknown.

## Independently evolving the finite pump

Index each matched pair of orthogonal positive and negative modes by j. Write $u_j=\sqrt{w_j}$ after absorbing phases, with $\sum w_j=1$. A single pulse prepares only pairs in those matched modes. The weights of all labels belonging to path i sum to its single-pair probability $p_i$. For d equal labels set $w_{i,r}=p_i/d$. This assumes any internal basis changes respect the four resolved paths. On those modes paired creation operators commute for distinct labels and square to zero for an occupied label.

In the two-quantum sector, use a bipartition by parity of the converted count. The rectangular interaction block R with rows for one pair has a column $\sqrt2 u$ for zero conversions and columns $u_k e_j+u_j e_k$ for two conversions with $j<k$. Hence
$$
 K=RR^t=I-2\,\mathrm{diag}(w)+3uu^t .
$$
For pulse area a the amplitude from zero conversions to jk is
$$
 -\sqrt2 a^2 u_j u_k(F_j+F_k),\qquad
 F_j=\sum_{n\ge0}\frac{(-a^2)^n q_{nj}}{(2n+2)!},
 \qquad q_0=\mathbf1,\quad
 q_{n+1,j}=(1-2w_j)q_{nj}+3\sum_k w_k q_{nk}.
$$
Indeed each even term of order $2n+2$ in the propagator connects the two columns through $R^t K^n R$. The recurrence matrix is nonnegative with diagonal $1+w_j$ and row sum $4-2w_j$. Thus $q_n\le4^n$ componentwise and $q_{n+1}\le4q_n$ by applying the same nonnegative matrix to $q_1\le4q_0$. The code sums twenty terms in 160-bit Arb balls and encloses the rest by a geometric series with first term $(4a^2)^{20}/42!$ and ratio $4a^2/(43\cdot44)$. The small-area statements assume the specified resonant, fixed-direction Hamiltonian. Arbitrary propagation phases between two distinguishable time bins need a different recurrence.

For incident energy 2 and negative partner mass M, the positive energy is $x=(4+m_L^2-M^2)/4$. The unsigned transverse hard-ray memory is $(x^2-m_L^2)(1/x+1/(2-x))$. Denote its LL and LH values by L and U, with signed path vector $H=(L,-L,U,-U)$. The per-pair reading after a double conversion into jk is the average of the two path values. The two-conversion probability is per preparation with exactly two incident quanta. At area .08 the single-conversion probability with one quantum is $\sin^2(.08)$.

|Labels per path|Double probability|Double over single squared|Mean H per converted pair|Same-path repeat|
|---|---:|---:|---:|---:|
|1|.0000257055|.63026060|−.03977771|0|
|3|.0000357619|.87682677|+.21748834|.28155307|

The single-pair mean is +.29843808. The [full table](confirm.log) contains all four areas and per-path output shares. The weak total-rate and share tolerances pass at .08. At area .4 the weak total-rate test already fails for both label counts despite retaining the signs.

## Uniform sign and a sufficient robustness test

For any two distinct matched labels, $w_j+w_k\le1$. The alternating series gives
$$
 l=1-8a^2/24\le F_j+F_k\le 1-6a^2/24+32a^4/720=h .
$$
Consequently finite-area probabilities are reweighted from the weak conditional distribution by factors in $[l^2,h^2]$ before normalization. For any signed per-pair reading bounded by L the difference of normalized expectations is at most $L[(h/l)^2-1]$, by bounding the normalized density ratio pointwise. At .08 the bracket is below .001073.

With d equal labels per path the weak conditional shares are proportional to $\phi_i=p_i(1-p_i/d)$. I interval-evaluated $\sum H_i\phi_i/\sum\phi_i$ over the entire independent ±.002 box, enlarging the result by the finite-area bound and the stipulated ±.01 readout error. Normalization is used for the exact identities. Evaluating their expressions on a box containing every normalized vector is conservative. For d=1 the evaluator uses $\phi_i=1/4-(p_i-1/2)(p_i-1/2)$ to control cancellation. An earlier generic power on an interval straddling zero returned an undefined enclosure, so the verifier uses a repeated product.

|Measurement|Outer interval including both allowances|
|---|---:|
|One conversion|[+.27700,+.31988]|
|Two, one label|[−.05962,−.02017]|
|Two, three equal labels|[+.19038,+.24474]|

**Unknown hidden degeneracies.** Even with arbitrary label splittings, condition on the two paths being different. In the weak limit their weights sum to $2p_i p_k$ for each pair of different paths, exactly the one-label law. Thus the same finite-area bound applies to this conditional mean. Let C be its conservative upper bound *before* the additive readout error, obtained above as approximately −.03017416. If R is the true fraction of same-path repeats among all double conversions, the overall readout is at most
$$
 (1-R)C+RL+.01 .
$$
A certified upper bound **R below .00997** suffices for a negative sign at this area. An observed count fraction alone needs a sampling and classification allowance. Alternatively, use the conditional distinct-path mean as a new target and keep the excluded repeat count in the record. This changes the target and can discard the discriminating information about label multiplicity.

## An attack using matched total suppression

Split just one path of weight p into $p-v$ and v, choosing $v=(p-\sqrt{p^2-2\delta})/2$ at $\delta=.025$. This adds $\delta$ to both weak double strength and unnormalized repeated-path weight. Choose either the positive or negative LL path. The two models have identical one-pair **path** probabilities, energies and leading soft readings. Their weak total suppression and repeat rate match exactly. At .08 the discrepancy in normalized suppression is only .00002003 and in repeat fraction .00000903. Yet the two per-pair means are **+.0377458** and **−.1142345**, respectively. Resolving which path repeats or measuring the internal state separately breaks this ambiguity. Full tomography of internal labels is a stronger calibration than the four path counts.

These are kinematic memory predictions conditional on stable hard rays, leading soft order, fixed axes and independently negligible pump/support transverse stress. The signal is dimensionless in the supplied mass convention with the distance and Newton prefactor removed. The calculation gives no absolute detector sensitivity. It does not control radiative loss, coherent overlapping hard directions, unresolved secondary decays or additional environmental records. A physical readout must bound those contributions within the signed error allowance or include them in a wider interval.
