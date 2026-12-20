# Does a finite spectral band distinguish how the reference moves?

[Local design before this test](bandplan.md) · [Independent momentum calculation](band.py) · [All limits and scores](band.log) · [0356 angular model](../LAW-0356/spectroscopy.md)

**Conditional yes.** At gap limit 1.8 the two reference cases are distinguishable given a separate bound on missing spectral strength. A restriction to low lines can even assign the wrong sign to the kinetic mixing. This test concerns the reduced angular model before transfer to a propagating field.

## How to pay for a finite band

Let A=100F be the calibrated force channel in the declared energy unit, Y the reference cosine, and $d_n=E_n-E_0$. Use matrix elements $A_n=\langle n|A|0\rangle$, and likewise for Y. The factor 100 balances the two drive amplitudes. We presume the linear response regime for each. Resolve the signed moment up to gap L by measuring powers at the same excitation energies,
$$
S_r(L)=\frac14\sum_{0<d_n\le L}d_n^r\left(|A_n+Y_n|^2-|A_n-Y_n|^2\right).
$$
A common phase reference, independent drives for each channel and their signed combinations, frequency calibration, weak probe and known angular ground state are required. Equal losses across the two drives are not assumed. The target is the complete signed sum $M_r=S_r(\infty)$.

For r=1 or 3 obtain separate upper bounds $U_X$ on the **full** positive moments $\sum d_n^{r+1}|X_n|^2$ for X=A,Y. Subtract a lower bound on the in-band positive sum to obtain $R_X$. The omitted cross sum obeys
$$
 |M_r-S_r(L)|\le \frac{\sqrt{R_A R_Y}}{L}.
$$
Indeed insert a factor $d_n^{-1}\le L^{-1}$ between the two vectors weighted by $d_n^{(r+1)/2}$ and use Cauchy–Schwarz after taking absolute values. The missing Y first diagonal moment is nonnegative and at most $R_Y/L$ with the second-moment budget.

This is sharp within the unrestricted spectral budget. Concentrate both remaining positive sums at one gap $d=L+\epsilon$, with amplitudes $\sqrt{R_A/d^{r+1}}$ and $\pm\sqrt{R_Y/d^{r+1}}$. The omitted signed moment approaches either bound as ε decreases. Both signs have identical positive diagonal spectra even outside the band. Without any budget or operator-domain restriction, an extra line can add an arbitrary signed amount to the moment while leaving the measured band unchanged. Even at fixed arbitrarily small extra equal-time variance, sending the line to high energy can defeat a positive-order moment. These are algebraic rival spectra, not alternative solutions of the frozen Hamiltonian.

The budget can come from an independent equal-time measurement of $\|(H-E_0)^{(r+1)/2}X|0\rangle\|^2$, or a justified high-frequency bound. Formally this is the squared norm of a first or second nested commutator acting on the ground state. A laboratory implementation still owes that short-time information. Here the evaluator supplies it via matrix-vector products, inflated by 1%. This is a full-spectrum input. It cannot be reconstructed from low-band data alone.

## Independent implementation

Use the same Hamiltonian and static calibration as 0356. Instead of periodic angular sampling, truncate momentum labels symmetrically about zero with **no wrap**. In the basis $e^{i(ma+nb)}$ the kinetic diagonal is $\hbar^2[m^2+(n+\kappa m)^2]/2$. For $\rho=2/(47+\sqrt{47^2-4})$, the exact Fourier coefficients of the relative log determinant are $-\log(45\rho)$ at zero and $-\rho^{|j|}/|j|$ at integer $j\ne0$, by expanding both logarithms of the factors $1-\rho e^{\pm ia}$. Cosines shift labels. Multiplication by J gives the derivative coefficients $iqp j\Gamma_j$. Multiply the static operators before projection to avoid spurious boundary products. The line sums use all retained eigenstates, including both signs. The earlier high-band answers were visible during design.

The first identity is $M_1=-100\hbar^2\kappa\eta\langle J\sin b\rangle/2$ with the inherited inertia D=1. The cubic identity for κ=0 is $M_3=100\hbar^4\eta\langle J\sin b\,\cos(a-b)\rangle/2$. Both pass the full-sum tolerance at 37 indices per angle. The last two cutoffs agree to the required absolute $10^{-7}$. The log uses zero as a placeholder for the inapplicable cubic formula at κ≠0. Numerical convergence alone provides no continuum tail certificate.

## Detector errors and power

Assume each measured power has a multiplicative factor in $[l,u]=[.997\times.995,1.003]$, allowing 0.3% gain error and at most 0.5% loss per line. Let δ be the largest deviation from one. With ideal in-band diagonal sums $P_{X,j}$, the guaranteed residual budget for the design is
$$
 R_X=U_X-(l/u)P_{X,r+1}.
$$
For a realized detector replace $lP$ by the corresponding measured positive sum, then divide by u. With independently bounded positive calibration the in-band signed bias is bounded by
$$
 b_{\rm in}=\frac{\delta u}{2l}(P_{A,r}+P_{Y,r})+.0002 .
$$
The two squared combination amplitudes sum to twice the separate powers. The factor $u/l$ covers inferring the in-band size from imperfect calibration. The additive term is a residual signed offset **after** combining the weighted channels. We assume separately calibrated positive drives with only the bounded multiplicative errors. Silent drives beyond the allowed losses, misassigned gaps, phase errors and common calibration drift need separate bounds.

For total bias $b=b_{\rm in}+\sqrt{R_A R_Y}/L$ and additive normal SD σ=.0007 on the signed reading, reject zero for an absolute reading above $b+1.960\sigma$. Assuming this same externally established bound under both hypotheses, the two-sided size is at most .05 and power at M is at least $\Phi((|M|-2b)/\sigma-1.960)$. The log reports this lower bound. A near-zero lower bound is inconclusive. Add $1.960\sigma$ to the bias radius for the nominal 95% design intervals. For κ take the extremal ratios using the positive Y first moment between $P_{Y,1}(1-\delta u/l)$ and $P_{Y,1}(1+\delta u/l)+R_Y/L$ and the independent static factor $-\langle\sin^2 b\rangle/(100\eta\langle J\sin b\rangle)$. These specific intervals presume exact static inputs, including η. They describe nominal forecasts, not observed confidence intervals from physical data.

|Case at L=1.8|Signed in-band sum|Tail before → after subtraction|In-band bias cap|Nominal 95% interval for indicated target|
|---|---:|---:|---:|---|
|κ=−.5, first|−.0268221|.0178725 → .0004635|.0007015|κ in [−.5512,−.4451]|
|κ=0, first|−.00000094|.0109497 → .0002368|.0006368|κ in [−.0429,.0429]|
|κ=.25, first|.0129959|.0097215 → .0002062|.0006439|κ in [.2047,.2952]|
|κ=1, first|.0488716|.0125974 → .0002647|.0008130|κ in [.9392,1.0587]|
|κ=0, cubic|−.0058230|.0028545 → .0000928|.0002744|Scaled cubic in [−.007562,−.004084]|

Both primary examples, the κ=1 first and κ=0 cubic moments, exceed .9999 lower power against zero separately. The cubic test loses its guarantee at L=.6, where the lower bound is .017. At L=.3 the diagonal cubic gives +.0007214 and the κ=−.5 first moment gives +.015979, both opposite to their complete signs. A high fraction of detected transitions is therefore an inadequate stopping rule without a weighted tail bound. No resource budget for obtaining the full positive moments to 1% has been demonstrated. Time and energy calibration, the trapped reference and the preparation apparatus remain physical inputs. This calculation does not require a ruler and does not exclude an underlying metric.
