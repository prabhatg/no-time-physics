# Stress from three separate groups of cells

[Design](deviceplan.md) · [Evaluator](device.py) · [Full results](device.log) · [Earlier classical contrast](../../LAW-0366-handoff.md)

**Drive two groups independently and read mean stress in a third.** This isolates a response that no additive, occupation-independent one-cell or two-cell energy can change. The separation of the three groups is essential. Tests using only strains of zero sum can miss this distinction.

I received the Hamiltonian, the two proposed couplings, the four-cell calibration and the previous classical result. The equilibrium enumeration, nonlinear mixed test and large-system contrast were derived independently of the primary implementation. The fourth derivative, finite-dose analysis and 64-cell extension are exploratory.

## Register and calibration

All four labelled pilots occupy four reference cells with equal weight at zero strain. Sum over all 256 assignments without discarding zeros. Use β=g=1, D=6, B=.04 and a=0 or 47/80. At occupancy k the Hamiltonian is

$$
 H_k(e)=D|1\rangle\langle1|+e[P_k+a(k-1)I]+B e^2I/2.
$$

A common linear prestress subtraction makes no difference to the derivatives below. For k=0 take the identity. At positive k put $p_k=1/(1+k)$, $t=\tanh(D/2)$, $q_k=[p_k-(1-t)/2]/t$ and project onto $(\sqrt{q_k},\sqrt{1-q_k})$. This gives the required Gibbs mean. The axis remains fixed under strain. No qubit is assumed to measure its own loading for free.

Let $w_k(e)=-\log\operatorname{Tr}\exp[-H_k(e)]$, $f_k=p_k+a(k-1)$ and $s=2q_k-1$. At k>0 the eigenvalue separation is $R=\sqrt{D^2-2Dse+e^2}$. Differentiating the free energy gives $w'_k(0)=f_k$ and

$$
 Y_k=B-w''_k(0)=(1-t^2)s^2/4+t(1-s^2)/(2D),\qquad
 W_k=Dt(1-s^2)/2 .
$$

Here W is the mean energy added by the unread measurement, verified from $P\rho P+(I-P)\rho(I-P)$. Both Y and W vanish at k=0. For $J_k=w'''_k(0)$ the evaluator differentiates the same two eigenvalues. It also diagonalizes all strained matrices directly and traces their product Gibbs weights to check the formulas.

For a strain vector $e_i=h r_i$, $\sum_i r_i^2=4$, set $X=\sum_i r_i f_{K_i}$. If F denotes the total free energy, then

$$
 \frac{\partial_h^2 F}{4}
 =B-EY-\frac{\operatorname{Var}X}{4},\qquad
 \frac{\partial_h^3 F}{4}
 =\frac{\kappa_3(X)+3\operatorname{Cov}(X,\sum_i r_i^2Y_{K_i})+\sum_i r_i^3 E J}{4}.
$$

All derivatives refer to zero strain. A count response per cell is $-\operatorname{Cov}(\sum_i r_i K_i,X)/4$. Thermal equilibration at each strain, a clamped sample and an exchange reservoir for energy are assumed. Number remains fixed during each trial.

|Quantity|Direct|Reflected|
|---|---:|---:|
|Mean energy injected per site|1.930407|1.930407|
|Extra softening EY|.0537135|.0537135|
|Uniform modulus with classical mean gate|.0252954|.0252954|
|Uniform thermal modulus|−.0284181|−.0284181|
|Nonuniform thermal modulus|−.1102890|−.1102890|
|Nonuniform count response|+.293750|−.293750|
|Stress curvature, $(3,-1,-1,-1)/\sqrt3$|−.0174903|+.1066469|

All central differences at step .001 met the $10^{-5}$ tolerance. The unstrained measurement channel injects energy even in a canonical sample. Its reset heat and the preparation cost require separate accounting. Negative curvature of F implies the prescribed strain would need support.

## Why the first nonlinear discriminator is insufficient

On the fixed-total-volume tangent plane $\sum_i e_i=0$, a permutation-symmetric cubic polynomial is proportional to $\sum_i e_i^3$. Indeed, its other generators contain $\sum_i e_i$. The third-order difference between the two models therefore disappears for **every** zero-sum pattern after adding a host energy $c\sum_i e_i^3/6$ to the reflected model with $c=-.107505944699$ in thermal units. The code checks all 84 nonzero zero-sum integer rows in $[-2,2]^4$ after RMS normalization. This rival uses one extra coefficient. Independent calibration of that coefficient would remove the freedom.

## A mixed response that survives arbitrary pair backgrounds

Let r distinct sites have independent strains. Only one derivative falls on any site. At fixed K the internal partition function factors, so differentiating its canonical average and then its logarithm gives

$$
 \partial_{i_1}\cdots\partial_{i_r}F
 =(-\beta)^{r-1}\kappa(f_{K_{i_1}},\ldots,f_{K_{i_r}}),\qquad r\ge3 .
$$

This remains exact in the presence of an arbitrary additive host energy made of terms each involving fewer than r controlled sites and independent of K. The mixed derivative annihilates these terms. No commutation of a local projector with its Hamiltonian is required. With a=0 and g=1 the right-hand cumulant is also the connected coincidence of the r binary outputs measured on the unloaded sample, provided their records are conditionally independent given K. Every mixed moment then factors into the same product of conditional means. Use different preparations for the mechanical assay and the record assay. An actual readout incompatible with the prescribed equilibrium could change the stress.

At β=1, measure the mean stress at 0 for the four sign combinations of equal strain h on cells 1 and 2. Divide the alternating sum by $4h^2$. This approaches $\partial_{012}F$. An additive pair host cancels even before taking the limit. The four-site calculation gives

|Derivative|Direct|Reflected|
|---|---:|---:|
|Three distinct indices|161301/1048576000|1053777/209715200|
|Decimal|.000153829|.005024800|
|Four distinct indices|−.000408998|+.001952530|

At h=.001 the three-index results agree with the exact values within $10^{-8}$. A hidden term $b\sum_{i<j<k} e_i e_j e_k$ with $b\simeq-.004870972$ makes the reflected cubic agree with the direct one. Subtracting an empty-pilot run recovers the distinction if the host remains unchanged and the empty configuration has no mixed coupling. Alternatively the four-index derivative survives the three-cell addition. An uncontrolled many-site free energy could spoof both. Even a microscopic pair interaction with hidden relaxing coordinates can generate higher effective terms after tracing out those coordinates.

## Exploratory finite-size bound and a way around dilution

Now let $N=\lambda L$ and $p(k)=\min(1,m/(k+1))$. Write $x_i=K_i-\lambda$, $d=E\Delta p(\mathrm{Bin}(N-1,1/L))$, $y_i=p(K_i)-E p-dx_i$. The residual y is centered and orthogonal to x by the binomial shift identity. The two centered slopes are $y_i\pm d x_i$. Expanding the three-site moment, the reflected value minus the direct value is

$$
 \delta=-4\lambda d^3/L^2-6d E[x_0 y_1 y_2] .
$$

Indeed $E[x_0x_1x_2]=2N/L^3$ by summing the triple centered site indicators for each labelled pilot. Exchangeability and the fixed total give $E[x_0\mid K_1,K_2]=-(x_1+x_2)/(L-2)$. For a single label, conditioning the centered indicator at site 2 on that at site 1 multiplies it by $-1/(L-1)$. In products over j distinct labels this factor is raised to power j by independence. Expanding y in this orthogonal basis, its constant and first levels vanish by symmetry and the two orthogonality conditions. Therefore $\|E[y_2\mid K_1]\|_2\le\|y_2\|_2/(L-1)^2$. Cauchy–Schwarz yields

$$
 |\delta+4\lambda d^3/L^2|
 \le \frac{12 |d|\sqrt{E[x^2y^2]E[y^2]}}{(L-2)(L-1)^2}.
$$

Thus the leading sign is positive for this decreasing gate at fixed positive density and sufficiently large L. The moments in the bound stay bounded by the uniform binomial moment bounds. For 512 pilots in 64 cells at m=4 the integer convolution in [device.py](device.py) sums all labelled assignments by occupancy weights. The direct and reflected responses are $8.71365652\,10^{-7}$ and $2.26142372\,10^{-6}$. The gap is $1.39005807\,10^{-6}$. The leading term is $1.39642431\,10^{-6}$ with an error bound of $6.06112\,10^{-8}$.

**Use three disjoint groups instead of single sites.** Read mean stress per cell in a group of 22. Independently compress two groups of 21 cells each. Exchangeability at equilibrium multiplies each response by $21^2$, giving .000384272 and .000997288. At fixed nonzero block fractions the contrast remains finite as L grows. This amplification requires a closed total pilot census, even if each block exchanges pilots freely. It does not apply to independent grand canonical sites where these distinct-site cumulants vanish. Taking a fast drive before redistribution completes is a different experiment. The time to equilibrate large groups is a separate resource.

## Exploratory measurement budget

For the small four-cell assay at h=.1, the raw four-corner stress contrast differs by only .0001948. Suppose each preparation gives a single ideal force reading in a range of width at most $R=1+3(47/80)$ in either model, plus a deterministic host offset. This assumes the force includes the hidden loading if present. Observing just the projector need not implement that force meter. With n independent fresh samples per corner, Hoeffding bounds the nearest-prediction error by $2\exp[-n\delta_{\rm raw}^2/(8R^2)]$ using only the corner means. A conservative sufficient count is about $8.52\,10^9$ **per corner** for 1% risk. This is a design bound, not a minimum. It ignores drift, correlations between preparations, and resolution. The larger strains listed in the log are formal extrapolations using the specified Hamiltonian.

No clock or length unit is derived here. Timing comes from external equilibrium and interrogation schedules. Cell membership, a thermal energy standard and strain axes are supplied. A fundamental metric compatible with the same records remains allowed.
