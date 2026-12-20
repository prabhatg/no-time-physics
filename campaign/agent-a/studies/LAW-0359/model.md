# Predicting conversion from elastic returns

[Protocol](protocol.md) · [Generator](source.py) · [Calibration](returns.dat) · [Predictions](prediction.dat) · [Withheld](held.dat) · [Scores](score.log) · [Independent evaluator](independent.md)

## A finite preparation

Work at total momentum zero, with invariant variable $s=E^2$, in the 0358 mass unit. Assume one excitation and three open, flux-normalized channels. They are P (neutral pump), L (light particle and antiparticle) and M (the normalized charge-even combination of the two mixed orderings). Assume spin and angular modes have been projected and the orthogonal charge combination is dark. A charge-blind incoherent mixture is not automatically that projection. Each input has the same **intensity per s** normalized on $[1.98^2,2.02^2]$. Prepare one incident quantum or pair, allow scattering to finish, count all returns to the same channel. Measure neither the species of the other outputs nor their phases in this test. Keep separate ensembles for final tags. A finite-energy packet with this sharp support has an unlimited time tail.

Let $T_{ij}=\int w(s)|S_{ij}(s)|^2 ds$ denote probabilities with outgoing index first. Let $d_i=1-T_{ii}$ and $B=T_{MP}/(T_{LP}+T_{MP})$. Silence and absorption into hidden modes count as unobserved loss, which must be independently bounded. With reciprocal probabilities set $x=T_{LP},y=T_{MP},z=T_{ML}$. After subtracting losses the three deficits are $x+y,x+z,y+z$. Therefore
$$
 B=\frac{d_P+d_M-d_L}{2d_P}
$$
in the closed case with $d_P>0$. A common unknown gain on all deficits cancels. This is a consequence of conservation and reciprocity. It does not fix the source strengths or imply a particular vertex. It works with background rescattering and nonconstant widths. Two deficit measurements suffice for an upper limit even without reciprocity. The [row argument and attaining examples](independent.md) use only unitarity. With four visible modes even exact reciprocal returns may fail. The permutations (PL)(M4) and (PM)(L4) give zero returns throughout, yet B is zero or one. A unitary identity gives no conversions so B is undefined.

## Dynamics used for the first test

The source model is a finite-rank perturbation of free continua of the [Friedrichs–Lee type](https://doi.org/10.1088/1674-1137/adcd4b). Define a mass-squared operator with diagonal blocks $b_X,\mathrm{diag}(m_j^2),t$ for X, twelve real modes Y and the three independent continua. The X–Y entry is $-.1m_jV_{0j}$, using [the reference 0358 source](../LAW-0358/protocol.md). Couple X to each continuum by the constant $g_i$ in the measure $d\nu_i(t)=2\sqrt{r_i^2-(t-c_i)^2}\,dt/(\pi r_i^2)$ on $[a_i,12]$. Here $a_i$ are the three squared thresholds, $c_i=(12+a_i)/2$ and $r_i=(12-a_i)/2$. Evolution at rest uses the positive square root of this operator. Positivity follows by eliminating the positive bath blocks in the quadratic form, since all $\int d\nu_i/t$ are finite and $D(0)>0$. The Hamiltonian conserves energy and total charge. A direct effective pair continuum is a new assumption. The [charged bubble calculation](bubble.md) replaces this part of the model.

With the retarded convention $(M^2-s-i0)^{-1}$ integrate the semicircle or solve its quadratic resolvent equation to obtain
$$
 J_i(s)=2/(c_i-s-i\sqrt{r_i^2-(c_i-s)^2}),\quad
 \Sigma=.01 C_{00}(s)+\sum g_i^2 J_i(s),\quad
 D=4+\mathrm{Re}\Sigma(4)-s-\Sigma(s).
$$
Use the branch decaying at infinity, continuous from above, and continue the open rims through the resonance to find its pole. In the bin put $q_i=g_i^2\mathrm{Im}J_i$. The rank-one solution is $S_{ij}=\delta_{ij}+2i\sqrt{q_iq_j}/D$. Along $\sqrt q$ the eigenvalue is $\bar D/D$, and all orthogonal vectors are unchanged. Hence S is reciprocal and unitary. The parent susceptibility is $1/D$, the dressed six-source block is $C+.01C_{:0}C_{0:}/D$ and its X cross column is $.1 C_{:0}/D$. No parent clamp is needed to measure the returns. The [data](source.log) include all three spacelike settings, pole $s_\star=3.999446-.081189i$ and residue $-1/D'(s_\star)=1.015014-.006928i$. The real crossing was tuned. The complex residue is not a probability.

The spectrum file contains s, quadrature weight, nine real and nine imaginary entries in row order for the reference. For P incidence the integrated fluxes in P,L,M are .420937, .868522, .710607, summing to the incident 2.000067 energy units. The [independent calculation](independent.log) uses a separate adaptive integration. Both the widths and the particle thresholds were supplied. Choosing the three central absorptive parts (.04,.022,.018) already favors B near .45. The test is whether a different instrument recovers that value without using the parts.

## What a coherence receiver misses

Prepare a reference path and a scattering path with the same vacuum plus single-quantum packet, launch probability q. On recombination their overlap is
$$
 \mathcal F=1-q+q\int w(s)S_{PP}(s)\,ds.
$$
Moving probability among outgoing pair states at fixed pump amplitude leaves this overlap invariant. The real and imaginary quadratures scale affinely in q for this preparation. The [two amplitudes](source.log) at q=.04 and .16 give contrasts .968418 and .873673. Full launch gives .210462. Squaring the latter gives .044294 while the energy-inclusive return probability is **.210459**. Their difference is the nonnegative complex variance of the elastic amplitude. A coherent receiver selecting just the original packet loses orthogonal temporal modes. This is distinct from the Gaussian bath visibility and from measuring a mixed final state with a species tag.

Even the full upstream spectral measure determines only the **sum** of partial cuts absent a channel projector or further dynamics. At the abstract measure level any positive split of that sum inside the bin preserves the pump self-energy if the sum elsewhere is kept fixed. One may need nonanalytic form factors to implement it. [An explicit Hermitian chain](rival.md) instead realizes nearly opposite branches with identical upstream resolvents, at the cost of broken time reversal. The same review gives a conditional two-sheet inversion with exact analyticity, and shows its finite-precision instability. Likewise a qubit's weak-drive curvature is two-point, but higher cumulants are not. Two finite contrasts alone cannot bound them without a norm or state restriction. For example a mixture of phases differing by integer multiples of a full turn at both commensurate test amplitudes preserves those readings while changing the curvature at zero.

## Error, power and interpretation

Let each displayed deficit be $D_i=g d_i+\epsilon_i$, with $g\in[.98,1.02]$, $|\epsilon_i|\le.002$ and each true unobserved loss in $[0,.003]$. The visible gain-scaled deficits then lie in $[D_i-.00506,D_i+.002]$. Evaluate $1/2+(d_M-d_L)/(2d_P)$ at the adverse corners after removal of loss. The [replication](independent.md) also enumerates the shared gain. This is an outer bound, without a claim that every noisy corner is a physical unitary. If spectral intensities differ from the common one by total variation t, enlarge both errors by $1.02t$. With t=.025 the reference widens to [.409732,.487208]. Central or edge weighting of M alone changes the point estimate to .480800 or .425350. Equal energy limits do not establish equal intensities.

|Synthetic case|P converts|Inferred B|Allowed with reciprocity|Allowed by row bounds|
|---|---:|---:|---:|---:|
|One tenth width|.147230|.449999|.423390–.474324|.160048–.736391|
|Reference|.789541|.449994|.445172–.454580|.194804–.704539|
|Four times width|.982180|.449992|.446121–.453681|.196320–.703147|
|Changed vertex control|.789745|.763995|.758870–.770196|.578459–.952936|

The last control resets the central absorptive parts. Its new readings correctly admit the old number. The point .76404 is an alternative fraction, not a claim that the historical model made these return predictions. The one tenth and fourfold controls scale the imaginary strengths, with the real part recalculated. The exact formula passes at better than $10^{-9}$ in all cases. The nonreciprocal capacities are sharp for exact reference data in the measurable unitary class. Add a circulating component and the independent tag test loses most of its power under the error allowances.

The [statistical plan and output](predict.log) apply to independent accepted P conversions before secondary reactions. Relative efficiency k changes the success probability to $kB/(1-B+kB)$, followed by bounded asymmetric misclassification. Apply the one-sided test to the worst observable null .488730 and alternative .729630. At 100 accepted tags reject from 58, giving size .04207 and power .99958. At 20, power .71768 misses .80. Without reciprocity the worst observable null is .729506, giving only .04127 power at 100 and .05171 at 10,000 for the same alternative and a re-sized test. A mathematical exclusion need not be statistically useful. The [score](score.log) also gives a stricter cut of 59 if allocating .01 to failure of independent calibration. Conditional size .02692 plus .01 stays below .05. Hoeffding needs 799,617 trials per port for three independent Bernoulli means at ±.002 and .01 joint failure, if that entire additive allowance is counting error. Systematic and gain uncertainty must be budgeted separately. At absolute efficiencies .8 and .72, about 181 pump entries suffice in expectation for 100 accepted conversions at the worst reference conversion bound. Correlated drift, revocation and shared selection can invalidate binomial sampling.

## Restoring measurement sensitivity

The [charged model](bubble.md) has an absorptive sum of about $2.694\times10^{-6}$ at 4. With the primary loading .04 and width, the true conversion .000149715 is below absolute error. Indeed a perfectly reflecting pump with zero conversions, and hence no defined branch, is compatible with the readings. Even conditional on nonzero conversion the [solver](gates.log) allows both extremes. The doubled vertex also survives these three noisy readings. It does not preserve every six-source response.

**Exploratory repair.** At the crossing, writing p for pump loading and q for total charged absorption, the conversion $4pq/(p+q)^2$ peaks at $p=q$ by $(p-q)^2\ge0$. Use the total linewidth from a separate pump scan, without its partial split. Set p to .0000027, retune the real crossing, prepare the three incoming spectra flat in $s=4\pm.0000054$, and change nothing between instruments. Compare against the doubled case with the **same** new pump and packet. [Code](match.py) · [Results](match.log).

|Case|P converts|Allowed B with reciprocity|
|---|---:|---:|
|Original, narrow packet alone|.000269|0–1|
|Both changes|.784873|.449890–.459312|
|Both changes, doubled amplitude|.754087|.764116–.776031|
|One half-width offset|.552926|.447849–.461235|
|Ten half-width offset|.009963|0–1|
|Tenfold wider packet|.146861|.428200–.479032|

These are planning numbers after inspecting weak conversion. The half-width is about .675 parts per million of the energy. Its reciprocal energy scale is about 740,741 time units at $\hbar=1$. No specific finite duration guarantees compact support. The [count instrument](records.md) does not resolve this width. A Lorentzian fit, prior knowledge of the width or an independent scan, angular and mode purity, a reference gap, clock coherence and control of the apparatus to this precision are expensive extra inputs. Even a perfectly narrow packet is insufficient with the old pump. An experiment would have to demonstrate all three matched preparations and rule out extra channels first.
