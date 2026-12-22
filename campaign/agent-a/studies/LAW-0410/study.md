# From the scattering amplitude to the charged data

## One proposed interaction

Keep the four-dimensional Lorentzian effective theory, three 16s and ordinary gauge matter parity of 0408. Work near a uniform vacuum, in natural units, with a real adjoint, a complex 126 and now a complex 10. The 45 selects B−L at the upper step. Define $M_I=g_Rv$ by the charged right vector, and let $\Delta_0=vE_{21}$. Use canonical kinetic terms and a complex bidoublet $\Phi=(\widetilde h_1,h_2)$. The [frozen](freeze.md) matching law at MI is

$$V_{\rm mix}=\frac{\kappa^2g_R^2}{1+x^2}\|(\Phi-x\widetilde\Phi)\Delta\|_F^2,\qquad
x=M_U/\overline M_{\rm Pl},\quad\overline M_{\rm Pl}=2.435\times10^{18}\ {\rm GeV}.$$

The B−L phase cancels in the norm. The column with zero curvature has $h_2=xh_1$. A common scalar interaction therefore produces a small admixture without the inverse-triplet vertex of 0409. Placing a unit Planck coefficient in this square is an ansatz. A dimension-five upper operator could contribute at this order through the adjoint background. Its coefficient, generator normalization, running, independent determinant bilinear and quartic coefficients are not fixed by gauge symmetry. No physical unit choice enforces x.

Let $Q=\sqrt{1+x^2}$, $C=(1-x^2)/Q^2$ and $S=2x/Q^2$. In canonical doublets $h=(h_1+xh_2)/Q$ and $H'=(h_2-xh_1)/Q$, the heavy squared mass is $\kappa^2 M_I^2$. The polynomial triplet terms and small positive matching mass in [the independent derivation](physical410.md) give a locally stable minimum before electroweak breaking, modulo gauge directions. They do not establish global stability of a Spin(10) completion.

The two quark couplings are $H\Phi+A\widetilde\Phi$ between the left and right doublets. Take $H^T=H$ and $A^T=-A$. A projects a conjugate vector times a B−L adjoint onto a 120, without a propagating 120. The corresponding lepton coefficients are H and −3A. Suppressing the other conjugate Yukawa and the 126 bidoublet contribution is a boundary restriction. The physical light matrices are

$$Q(U,D,E,N)=(H+xA,\ xH+A,\ xH-3A,\ H-3xA).$$

The 126 supplies Majorana mass. No global PQ symmetry or forced axion. If A vanished, $D=xU$, a hierarchy with zero physical mixing and identical relative spectra. The skew term is supposed to generate mixing without destroying the hierarchy.

**Scattering.** The heavy couplings are $U'=(A-xH)/Q$ and $D'=(H-xA)/Q$. Direct substitution gives $CD'=U-SD$ and $CU'=D-SU$. The right Goldstone rotates the light field as well. In the annihilation channel the low-energy contact multiplied by $M_{H'}^2/(M_{H'}^2-\hat s)$ is the full heavy exchange. Nominal growth $\sqrt{\hat s}/v$ becomes $M_{H'}^2/(v\sqrt{\hat s})$. At ten heavy masses the absolute exchange/contact ratio is 1/99. Near the pole a width and coupled channels matter. At κ=1 there is no broad on-shell longitudinal-vector window below the heavy mass. The identity is useful for **any** x. It cannot distinguish the Planck lock from a rival. See [physical410.md](physical410.md) for the field shift, normalization and physical caveats.

## Running and thresholds

One more real vector changes $8+2(35)+1$ to $8+2(35)+2=80<152$, giving $b_0=12$ above MU. This is gauge asymptotic freedom only. The extra real color six contributes $(0,0,1,1)$ to the upper real trace in L,R,X,3 order, $X=\sqrt{3/8}(B-L)$. At MI the extra heavy complex SM doublet contributes $(3/5,1,0)$. The total traces are $(72,68,63,75)$ and $(5.4,1,0)$. Between the thresholds the slopes are $(-3,-7/3,11/2,-7)$. See [exact trace routine](coeff408.py), [modified spectrum](portal.py) and [running log](corrected.log).

With $t=\ln(\mu/M_Z)/(2\pi)$ and inverse couplings a, integrate $a'=-b-B(1/a)/(4\pi)$ componentwise, matching with the [0408 convention](../LAW-0408/model.md) and solving all three low-energy inputs. There are no remaining gauge degrees of freedom. The κ=1 DOP853 root agrees with integral iteration to relative tolerance $10^{-7}$. The old rounded-input reference still yields MI $1.4765\times10^{10}$ and MU $5.2714\times10^{15}$ GeV.

|κ|MI, GeV|MU, GeV|Inverse unified coupling|x|
|---|---:|---:|---:|---:|
|.5|5.0856×10⁸|2.8348×10¹⁶|44.410|.011642|
|1|5.1397×10⁸|2.6796×10¹⁶|45.726|.011005|
|2|5.1945×10⁸|2.5329×10¹⁶|47.043|.010402|

[Directed interval calculation](box.py) · [enclosures](box.log). For admissible roots with inverse couplings ≥5 throughout, both log intervals between 0 and 7 in t units, all κ and all three gauge inputs within five quoted errors, $\log_{10}(M_I/{\rm GeV})\in[8.349,9.101]$ and $\log_{10}(M_U/{\rm GeV})\in[16.121,16.712]$. Starting from the reciprocal bounds, intersect each root equation with interval enclosures of normalized inverse-coupling integrals on 32 subintervals, keeping the common scalar-log dependence in the linear combinations. This bounds existing roots, not global existence or uniqueness. At central gauge inputs the log MI enclosure is [8.663,8.763]. All are well within the charged interpolation grid. The Gaussian input priors have tails outside the certified box. The [0408 inputs](inputs.tsv) are benchmark summaries with diagonal errors.

## Decisive charged test

Use [Antusch, Hinze and Saad, Table 2](https://arxiv.org/pdf/2510.01312#page=14) as in 0409. [data.py](data.py) interpolates central values and errors in log scale. This tests a law imposed directly at MI. It does not reconstruct general GUT matrices run down through flavor thresholds. At fixed gauge parameters, remove a common unitary congruence and use the Takagi basis of H. This leaves three positive singular values and three complex skew elements. The no-mixing Majorana choice in this basis spends a separate orientation assumption. The arbitrary-phase test below includes every choice of these nine coordinates.

Denote the increasing quark singular values by $(u,c,t)$ and $(d,s,b)$ only in this argument. Put $q=\sqrt{1-|V_{tb}|^2}$. The entire skew texture requires

$$s\sqrt{1-q^2}\sqrt{1-z^2}-d \le x(c+u)+bqz,\quad
z=\min\left(1,\frac{(1+x^2)\sqrt{s^2+(b^2-s^2)q^2}+2xc}{b(1-x^2)}\right).$$

A common congruence puts the left top direction last. The right bottom tilt is bounded by z since $(1-x^2)D^T=2xU-(1+x^2)D$. Remove the rank-one bottom piece and compress to the light plane. The compressed skew block has exactly equal singular values. The nuclear distance needed to open their gap is at most the symmetric contribution $x(c+u)$ plus the removed bottom contribution $bqz$. The two compressed light singular spaces lose at most their projection factors in the displayed lower bound. [Complete independent proof, aligned saturation and CP counterexample](bound410.md).

**Releasing x cannot fix it.** Frobenius orthogonality gives $x\le\|D\|_F/\|U\|_F$ for $0\le x<1$. Use this upper bound, $\sin\theta\le\theta$ for the two small CKM angles and $\sqrt{1-y}\ge1-y$ for projection factors. [bounds.py](bounds.py) uses rational outward roots, all endpoints in sixteen subintervals of each log-scale segment, and the full rectangular ranges of the marginal errors. A positive lower bound on left minus right excludes every matrix, with no assumption on right rotations or CP phases.

|Componentwise errors|Guaranteed positive gap in Yukawa units|Required q|Minimum extra down-only operator norm|
|---:|---:|---:|---:|
|5|7.68×10⁻⁵|>.1011|>3.62×10⁻⁵|
|10|5.46×10⁻⁵|>.0850|>2.55×10⁻⁵|
|15|3.02×10⁻⁵|>.0694|>1.40×10⁻⁵|
|20|Inconclusive|>.0530|No positive certificate|

For a down-only defect Z of norm δ, enlarge the x numerator by $2\delta$ since $\|Z\|_F\le\sqrt3\delta$. Add $2\delta$ to the numerator of z and to the light-block gap allowance. The former follows by applying the transpose identity to $D-Z$, the latter by the nuclear norm of a two-dimensional compression. At the nominal scale q is .04567. Even the 15-error rectangle fails, giving a conservative **χ² >225** anywhere for either texture in the diagonal summary model. The 20-error enclosure fails to certify rejection. The five-error result is the prespecified gate. [Exact outputs](bounds.log).

[Direct fit](fit.py) · [witnesses](fit.log). Minimize all thirteen standardized residuals, wrapping the CKM phase. Use 32 bounded local searches per hypothesis, seed 410. Parameter coordinates are logarithmic magnitudes, three phases and optionally log x. The displayed points are attainable upper bounds on the minimum. Nonconvex optimization gives no proof of global optimality.

|Portal|Best trial χ²|Nominal dof|Trial χ²/dof|Certified lower χ²/dof|
|---|---:|---:|---:|---:|
|Locked|17,104.31|4|4,276.08|>56.25|
|Free|13,588.50|3|4,529.50|>75|

Both stop here. The failed trials are not physical boundary data for Yukawa running to MU. There is no certified perturbative charged solution and no full-model prediction of proton fractions or light masses. In particular the index test and one tree cancellation do not establish perturbativity of the remaining theory.

## Statistics and the error found by Lean

The [freeze](freeze.md) used a wrong quadratic coefficient in a supplementary statistic. See [exact correction](erratum.md). With u,d,e now **squared Frobenius sums**, the corrected small root is

$$z=x^2=\frac{2(9d-e)}{8u+\sqrt{64u^2-4(e-d)(9d-e)}}.$$

The original [score](portal.log) and [refinement](refine.log) are retained only for audit. The corrected inferred x at central matching is .01414738 with log SD .01273, versus .01100460 from the portal. The numerical change is small but the earlier equation is false. All statistics based on the new root are retrospective.

[corrected.py](corrected.py) propagates errors by implicit differentiation and integrates the Gaussian density of log x over the same gauge and κ priors for both models. There is one normalized extra log-uniform coordinate in the free model. The charged likelihood and this statistic use the same masses. They are never multiplied. In 16,384 points the direct corrected fixed/free ratio was .231, with only nineteen effective draws. [refine.py](refine.py) translates the three Gaussian coordinates along the local residual gradient and uses the exact Gaussian density ratio. Four scrambled repeats with 16,384 points each give fixed/free **.20453** (replicate SD .000079), free/fixed **4.89**, and a two-sided predictive tail **.001065**. Each shifted evaluation has effective size over 1,240. This misses the specified ten-to-one odds threshold. It is entirely possible for a wide rival prior to give modest odds despite a small fixed-model tail. The independent matrix obstruction decides.

Power for a two-sided 5% rejection of zero log residual is computed by shifting the predictive mixture. A factor 1.25 upward shift gives .813 power, a factor 1.5 gives .999. About 1.29 in either direction gives 90%. This is conditional on frozen threshold and measurement uncertainties. Unmodeled order-one Wilson coefficients could dominate them.

## Exploratory rank-one challenge

Keep the same angle and set $A\mapsto A+T$ with $T=yy^T$, one complex family vector, including the −3 lepton weight. The symmetric piece evades the skew degeneracy. At central inputs one can prove $\|(1-x^2)T/Q\|_2>.0013$ for this correction to work. Absorb $xT/Q$ into the common symmetric up term. The remaining down defect is $Z=(1-x^2)T/Q$. In the top frame $|D_{33}|\le xt+\delta$ but also $|D_{33}|\ge b\sqrt{1-q^2}\sqrt{1-z^2}-s q z$ with the enlarged z above. [extra.py](extra.py) checks the squared bound at .0013. An earlier weaker cosine relaxation gives only .00116. The required term exceeds a unit $x^2$ coefficient by more than a factor ten.

[Search](repair.py) · [Two independent high-precision checks](verify410.md). Rows 4 and 8 of [the candidates](repair.txt) have norms .00336683 and .00337166 and reproduce all thirteen summaries, including $\delta=1.139$ and positive J. In the family class tested, zero extra symmetric rank is impossible and rank one is numerically sufficient. Six new real coordinates were spent. A differential calculation gives numerical rank 13 in 15 dimensions. Adding the magnitudes of two right-handed CKM entries restores rank 15 at both examples. These directions change physics. The exercise neither derives the symmetric spurion nor proves perturbative running, a natural vacuum, or unique right mixing. It is outside the competition.

For fresh searches redirect these commands to new files and compare by residual, not parameter equality.

```bash
python fit.py 0 32 > new-fixed.txt
python fit.py 1 32 > new-free.txt
python repair.py --search > new-repair.txt
python ind410.py repair.txt
```

The third step starts from the archived fixed trial. The high-precision evaluator uses rows 4 and 8 of the saved file with independently implemented Hermitian spectra and commutator phases. Do not assume a fresh optimizer will preserve that row order.
