# From an information ruler to a test of the weak current

## What the record contributes

See [prior work and decision rule](ranking.md). For a common preparation of six named qutrits, start from $\sum_{s=0}^2 |s,s\rangle/\sqrt3$ and encode each side by $|s\rangle\mapsto\sum_r|r,r+s,r-s\rangle/\sqrt3$, arithmetic modulo three. No flight time enters the dimensionless reading

$$d(i,j)=3-\max_{k\ne i,j} I(i:j\mid k)/(2\ln3),\quad d(i,i)=0.$$

[geometry.py](geometry.py) constructs the state and checks all 64 reductions. Each pair is maximally mixed. Triple entropies are $\ln3$ within one branch and $3\ln3$ otherwise. Conditional information therefore gives 2 hops within a branch and 3 between. A device needs reproducible state preparation and joint three-port records. Independent pair data give zero information about the partition. The same exterior state on a different graph yields identical results. No unique microscopic distance, Planck area or elapsed time has been established.

**The proposed physical law.** Three different complete families repel on this internal space with energy $-\epsilon\sum_{i<j}d_{ij}$, $\epsilon>0$. Only the ground configurations are used. For n same-branch pairs the sum is $9-n$. Pigeonhole requires at least one, so the 18 maximizers have the same 2,3,3 triangle and the other two have 2,2,2. Labels and the location of our apparatus add no adjustable orientation. In a thermal control, split to unsplit odds are $9\exp(2\epsilon/T)$ with Boltzmann constant one. Even at infinite temperature 90% are split. The unsplit configurations instead give an exact repeated light mass. Neither separate quenched placements nor a permutation-invariant average repairs the hierarchy. Exchange between configurations during observation would need an extra dynamics.

This is an internal service of distance to unification. Its price is a three-family occupation law and a new matter vertex. The record does not say which states carry matter, that they repel or that profile overlap sets a coupling.

## A local action and its limits

Use separate canonical chiral fields with the Standard Model kinetic terms. At matching the interactions are $\bar Q_L Y_u\tilde H u_R+\bar Q_L Y_d H d_R+\bar L Y_e H e_R+\bar L Y_\nu\tilde H N_R$ and the right Majorana term with its standard factor 1/2, plus conjugates. A scalar profile only weights each local vertex. The Euclidean embedding and the kinetic cancellation if this assumption is changed are in [the physical audit](phys413.md). For normalized amplitudes proportional to $\exp[-|z-z_i|^2/(2\sigma^2)]$ completion of the square gives a translated common squared-profile integral times $\exp[-d_{ij}^2/(4\sigma^2)]$. [Lean](Work.lean) proves the axis integral. Separability gives the five-axis product.

Write $a=e^{-4\lambda}$ and $b=e^{-9\lambda}$. With the closest pair first,

$$K=\begin{pmatrix}1&a&b\\a&1&b\\b&b&1\end{pmatrix},\qquad
Y_f=g_f P_f K P_f,\qquad P_d=\operatorname{diag}(1,1,e^{i\varphi}),\quad P_u=P_e=I.$$

All $g_f$ are positive. Take $Y_\nu=Y_u$, $M_R=(M_I/g_R)I$ and no left Majorana mass. The primary gives $a=1/3$ by postulate. The logarithmic-width control varies each charged sector independently. See [the freeze](freeze.md) for the normalized priors. Neither choice derives widths from dynamics. The exact tree argument is at the inherited matching scale. Thresholds that break family exchange are additional tensors.

## Two independent obstructions

1. **Eigenvalues.** The odd vector $(1,-1,0)/\sqrt2$ has eigenvalue $1-a$. The other eigenvalues are $1+a/2\pm\sqrt{a^2+8b^2}/2$. Since $0<b<a<1$ the odd line is strictly lightest. The phases preserve singular values. Testing the lighter even eigenvalue on $(1,1,-2)/\sqrt6$ gives an upper bound $1+a/3-4b/3$. The polynomial identity in [Work.lean](Work.lean) with $t=e^{-\lambda}$ gives $4(1-b)\le9(1-a)$. Hence **middle/light ≤ 8/3**. The limiting small-width-parameter ratio attains this supremum. [The charged box](geometry.log) already needs 409.8, 17.58 and 206.88 respectively at nominal matching.
2. **Eigenvectors.** Exchange of the closer pair commutes with both left quark Gram matrices. Thus the same light line decouples, $\theta_{12}=\theta_{13}=0$, $J=0$. The physical CP phase is then undefined. For *any* exchange-respecting complex vertex with nondegenerate masses the isolated line may move in the mass ordering but an entry of CKM must have magnitude one. Even the relaxed data box has every squared magnitude below .9984. This argument includes the symmetry of the pure preparation under a compensating swap of unused ports. See [the independent proof, perturbation limit and exceptions](sym413.md).

**Propagation.** Both active and sterile labels carry the same exchange. The mass matrix, ordinary electron matter potential and weak current preserve its eigenspaces. A product of such layers does too, as does its evolution limit. An electron is odd and a muon even at production and detection. Therefore $P_{\mu e}=0$ including phases, changing matter, antineutrinos and arbitrary path lengths. An odd sterile channel could change disappearance. [Z3](geometry.py) checks closure and both real quadratures of detection. Extending this appearance claim to unordered arbitrary kernels would require rechecking the lepton parities.

## What failed in the fit

[Input](data.py) follows [Antusch et al., Table 2](https://arxiv.org/pdf/2510.01312#page=14) and 0412 with linear interpolation in log scale, running dimensionless Yukawas and angles in radians. Require all 13 marginal five-error intervals. This rectangular diagnostic does not need a correlation matrix. The independent Gaussian loss is an auxiliary comparison only. For fixed widths the weighted least-squares scale is the projection onto each eigenvalue vector clipped to its interval. The heavy even rotation satisfies $2\beta=\operatorname{atan2}(\sqrt8 b,a)$. The phase spans the 23 angle between $|\beta_u-\beta_d|$ and $\min(\beta_u+\beta_d,\pi-\beta_u-\beta_d)$. Profile it by projection. Pick the cheapest unphysical phase representative, giving zero loss for δ, and separately check $J\ge2.8404\,10^{-5}$ on the charged box. This is the same data, counted once.

|Model|Continuous settings|Profile χ²|Verdict|
|---|---:|---:|---|
|Purity overlap|4|730185.13|Fails|
|Free widths|7|384341.93|Fails|
|Independent charged values|13|0|Comparator|

The [numerical control](charged.log) uses differential evolution with seed 413 for three widths. The seed is an implementation choice. The verdict needs no minimizer. Each pair with central values $l,m$ contributes at least $(m-8l/3)_+^2/(\sigma_m^2+64\sigma_l^2/9)$ and the two absent angles contribute their squared pulls. This gives χ² ≥384332.81. To upper-bound evidence use the peak on that constrained set for either normalized prior. For the independent comparator use only its one-error box of log prior mass −93.444 and likelihood at least the unconstrained maximum times $\exp(-13/2)$. Even awarding the constrained model the peak phase likelihood, $\log_{10} BF_{\rm rule/free}<-83413$ **in this Gaussian diagnostic**. Huge tail extrapolations have no calibrated experimental meaning. The algebraic failure of the five-error box is the decision.

## Scope of the stronger checks

[Independent placement audit](sym413.log) covers all 400 ordered choices of unordered three-port left and right subsets. Row and column permutations leave singular values invariant. With one positive Gaussian per sector even independent chiral subsets on these ports cannot fit the up hierarchy. Positive mixtures can evade that extension. Conversely [the triangle test](triangle.md) allows arbitrary common positions and independent widths, with only one kernel per sector. The two results cannot be combined into a theorem for arbitrary independent placements. Unrestricted warped flavor models remain outside both tests.
