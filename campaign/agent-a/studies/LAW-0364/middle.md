# LAW-0163 through LAW-0363 · What the census must overcome

[201-row screen](middle.tsv) · [Design](protocol.md) · [Agent B #768](https://github.com/prabhatg/no-time-physics/pull/768)

I checked the [cumulative record at #767](https://github.com/prabhatg/no-time-physics/blob/15c0ca3c384d890c55a44fd1f10b87cb683355e5/docs/evidence.md) for every ID from 0163 through 0363. The tab-separated screen gives each index title, report path relative to this directory and one implication or restriction. The [0182 supplement](../LAW-0182-joint/README.md) shares its parent row. I checked selected primary reports and supporting derivations, including those linked below, and used the [0363 review](../LAW-0363/audit.md) for additional context. I did not replay the historical experiments. This is an internal precedent and counterexample search, with no external priority claim. I received the proposed census, the spin-filter question and B’s review context. The exploratory construction at the end uses the scalar assignment in the current design. Its proof does not use the primary numerical results.

## Earlier calculations that change the interpretation

* **The cancellation was already visible.** [0173](../LAW-0173/induction.md) used precisely the scalar, Weyl and gauge weights, including the gauge contact, and normalized each real component to one resolved mode per volume element. [0346](../LAW-0346/README.md) separated the Euclidean prescription from an uninformative triangular determinant. [0352](../LAW-0352/spectrum.md) tabulated the signed volume and Einstein weights, $-62-2n$ and $1+n-24ξ$ for n extra Weyls. [0353](../LAW-0353/ordercheck.md) explicitly reported the zero with three singlets at conformal coupling. [0361](../LAW-0361/gravity.md) and [0362](../LAW-0362/literature.md) reiterated it. B’s generation formulation gives a reason to ask which spin moments lift the zero. Choosing three families by requiring zero is a new physical premise. Attraction alone would use a strict inequality.
* **A signed count can conceal a normalization obstruction.** In 0173, $0\le f\le1$ and $\int u f(u)du=16π^2$ imply $M_f=\int f\le4\sqrt2π$. The common moment proof applies to each independently normalized profile. At the conformal three-family point, even discarding the negative vector term gives $M_{\rm ind}^2\ell^2\le48/(12\sqrt2π)\simeq.90032$ with the 0173 reduced Planck convention. For positive mixtures of exponentials with these mode counts, Cauchy–Schwarz tightens this to $2/π$. Thus a strictly positive sign would still miss the specific unit-strength target under this normalization. Choosing a different target or a bare term changes the question. The signed volume rank remains −68. Compare [0200](../LAW-0200/README.md) and [0203](../LAW-0203/README.md) on distinct spectrum choices that cancel a volume contribution, and [0353](../LAW-0353/README.md) on fixed-volume variation.
* **A propagator does not select a determinant.** [0188](../LAW-0188/spin/README.md) found an obstruction to a positive affine-exact Weyl stencil in all 36 tested 3+1 orders under its unit-contact assumptions. [0192](../LAW-0192/README.md) tested the corresponding Ward constraint. [0213](../LAW-0213/README.md) found a tuned stress crossing that failed another scale test. [0221](../LAW-0221/README.md) gave reciprocal responses with identical driving and different vacuum stress. [0338](../LAW-0338/README.md) compared inequivalent order weights. [0361](../LAW-0361/gravity.md) gave an auxiliary determinant invisible to the calibrated source. [0362](../LAW-0362/poles.md) exposed two unstable modes of the layer inverse. A filter on a Euclidean trace avoids invoking those modes only by making an additional choice of measure.
* **One common geometric origin does not guarantee equal spin resolution.** [0287](../LAW-0287/README.md) separated two- and four-derivative response. [0295](../LAW-0295/README.md) found free dispersion equality vulnerable to loops. [0336](../LAW-0336/README.md) found a factor of 32 between normalized logarithmic corrections for two responses. A tensor product of representation indices alone does not imply independent samples or independent factors of a cutoff. The [0297](../LAW-0297/README.md) singlet argument has anomaly and exact symmetry assumptions. It does not identify the sign-repair fields of [0362](../LAW-0362/sign.md).
* **The geometry correction has an internal predecessor.** [0222](../LAW-0222/README.md) obtained a restricted de Sitter inversion. [0223](../LAW-0223/inverse.md) already gives $H=a_0a_1/\sqrt{6\int_0^1 x(1-x)a^4 dx}$ in the thin expanding case and exactly in a null-dependent conformal metric. It reconstructs H from the full distribution of predecessor fractions, up to an irrelevant translation in logit coordinate. The six numerical checks used the true distributions. [Matched summaries](../LAW-0223/README.md) leave a factor $\sqrt5$ ambiguity in H. [0344](../LAW-0344/README.md) distinguishes direct transport from the extra curvature tail. [0363](../LAW-0363/bulk.md) went on to test driven composition. The [0364 comoving reader](countplan.md) uses extra rail and timing information. It answers a different finite-dose question. [0333](../LAW-0333/README.md) and [0334](../LAW-0334/README.md) explain why variable sampling intensity matters. Neither a clock nor a rod becomes absolute under a free common rescaling. A fundamental metric with the same records remains admissible.

## An independent adversary for any finite number of infrared derivatives

The following concerns positive resolution filters on an external Euclidean trace. It extends the two-scale freedom of [0173](../LAW-0173/induction.md). It preserves the count normalization, the common scalar and fermion prescription, and even the full signed flat volume profile. It relaxes the specific powers of the layer transform. It challenges inference of those powers from limited calibration.

Fix any nonnegative integer m. Put $n=m+2$, $y_j=j+1$ for $0\le j\le n$, and $H_{n+1}=\sum_{j=0}^n 1/y_j$. Define
$$
 c_j=(-1)^j{n\choose j}(H_{n+1} y_j-1).
$$
The nth difference of a polynomial of degree below n vanishes, so $\sum c_j y_j^k=0$ for every integer $0\le k\le m$. Also
$$
 \sum_j c_j/y_j^2=0,\qquad \sum_j c_j/y_j=-1/(n+1).
$$
Indeed the binomial sums with denominators $y_j,y_j^2$ and no linear multiplier are $1/(n+1)$ and $H_{n+1}/(n+1)$. Integrate $(1-t)^n$ against 1 and $-\log t$ on [0,1]. The latter value follows by rewriting $-\log t=\int_t^1 dx/x$ and summing a finite geometric series.

Let p and q be the positive and negative parts of c divided by their common total B, with both taken positive. Set $λ^2=E_p[y^{-2}]=E_q[y^{-2}]$. For either distribution d define
$$
 f_d(u)=E_d[\exp(-λ y u/(4π))].
$$
Both filters stay in [0,1], equal one at zero, and have matching derivatives through m there. Both integrate to $16π^2$ with weight u. Yet $M_q-M_p=4π/[λ B(n+1)]>0$. This is a statement about M for each filter, defined as the unweighted integral.

Write F for the common fermion and scalar filter and V for the vector and matched ghost filter. Use $p,q$ below as shorthand for the corresponding filters. Compare
$$
 (F_+,V_+)=((29p+17q)/46,p),\qquad
 (F_-,V_-)=((17p+29q)/46,q).
$$
At the massless three-family conformal point both have identical signed flat profile
$$
 (4-2\cdot48)F+2\cdot12 V=-34(p+q)
$$
at **every** u. Integrating this profile with the same determinant convention therefore cannot distinguish the models. Nevertheless their Einstein sums are
$$
 48(M_F-M_V)=\pm\frac{408}{23}(M_q-M_p).
$$
For m=1 one can check by hand with $p=(13,0,189,0)/202$, $q=(0,57,0,44)/101$, $λ^2=17/101$. The unscaled expectations of $1/y$ are respectively $38/101$ and $79/202$. A measurement sensitive to the next order, or separate finite-momentum spin responses, can distinguish these alternatives. They do not match a fully specified spin function at all momenta. This adversary changes the filter family and requires no claim about positive Lorentzian dynamics or realizability on an order.
