# How much current data suffice to reconstruct a shear spectrum?

[Independent plan](cutplan.md) · [Explicit spinors](cut.py) · [Numerical checks](cut.log)

I received the target amplitude identity, masses, charges, test energies and Fourier convention. I did not use the primary evaluator. The absolute normalization passes. The angular reduction below is an exploratory deduction after the primary forecast. **One linear polarization, a binary angular threshold and the recoil magnitude suffice for the inclusive shear in the free isotropic class.** An angle-integrated current spectrum without the cut fails.

## Pair vertices

Use metric +−−−, upper spatial components, positive-frequency vacuum Fourier transform $W_{OO}(P)=\int d^4x\,e^{iP\cdot x}\langle O(x)O(0)\rangle$ and relativistically normalized states with measure $d^3p/[(2\pi)^3 2E_p]$. In the rest frame $P=p+k=(\sqrt{s},0)$ and $r=p-k=(0,\sqrt{s}v\mathbf n)$ where $v=\sqrt{1-4m^2/s}$. Each pair contains one particle and one antiparticle, hence no identical-particle divisor. Integrate the squared pair creation matrix element over $d\Phi_2=(v/8\pi)d\Omega/(4\pi)$. Neither a time-ordered imaginary part nor a probe coupling is included. A density defined as $W/(2\pi)$ differs by this factor.

For the complex scalar the free current and Hilbert stress matrix elements are, up to convention on the current sign,
$$
 J^\mu=q r^\mu,\qquad
 T^{\mu\nu}=-p^\mu k^\nu-k^\mu p^\nu+\eta^{\mu\nu}(p\cdot k+m^2)
   +\zeta(P^\mu P^\nu-\eta^{\mu\nu}s).
$$
The last term drops from xy in this frame. For a Dirac particle and antiparticle, on shell,
$$
 J^\mu=q\bar u(p)\gamma^\mu v(k),\quad
 T^{\mu\nu}=\tfrac14\bar u(p)(\gamma^\mu r^\nu+\gamma^\nu r^\mu)v(k).
$$
The explicit spinors obey the free equations and completeness. Both currents and both tensors have zero contraction with P. Each spin amplitude satisfies
$$
 |T^{xy}|^2=|r_x J^y+r_y J^x|^2/(16q^2)
$$
where x,y on r denote Euclidean components. Dropping interference between the two summands halves the scalar answer, while it can overestimate the Dirac result.

The spin sum $M_{ij}=\sum J^i\overline{J^j}$ has the isotropic form $A\delta_{ij}+B n_i n_j$. For a scalar $(A,B)=q^2s(0,v^2)$. For a Dirac field the gamma trace gives $2q^2s(1,-v^2)$. The angular expectations of $n_x^2,n_x^4,n_x^2 n_y^2$ are $1/3,1/5,1/15$. Consequently
$$
 W_{xx}^J=\frac{v}{8\pi}(A+B/3),\qquad
 W_{xyxy}^T=\frac{v}{8\pi}\frac{|\mathbf r|^2}{24q^2}(A+2B/5).
$$

|Field|$W_{xx}^J$ in $q^2s/(24\pi)$|$W_{xyxy}^T$ in $s^2/(480\pi)$|
|---|---:|---:|
|Complex scalar|$v^3$|$v^5$|
|Dirac|$2v(3-v^2)$|$v^3(5-2v^2)$|

Both cuts vanish below and at threshold. A real scalar has half the complex scalar shear weight and lacks this charged current. The shear is the xyxy entry. A normalized symmetric polarization with xy and yx each $1/\sqrt2$ couples to $\sqrt2 T^{xy}$. Thus its decay width at unit stress coupling is $W_{xyxy}^T/\sqrt{s}$. This reproduces the familiar spin-two thresholds and normalization in [Sec. 3.1 of Kraml et al.](https://doi.org/10.1140/epjc/s10052-017-4871-0) and [Phys. Rev. D 107, 115034](https://doi.org/10.1103/PhysRevD.107.115034). [A 2026 scalar vacuum-polarization analysis](https://arxiv.org/abs/2607.18180) also treats the two transverse form factors. The free vertices and weights are established theory. [A November 2026 preprint](https://arxiv.org/abs/2611.25055) computes current and stress coefficients at interacting fixed points, a distinct problem. Searches for angular reweighting and graviton decay factorization did not establish priority for the specific threshold below.

## One angular bit

Use a calibrated x-polarized vector source and retain per-launch outcomes. Let $u=|n_x|$. The angular measure for unweighted directions becomes du on [0,1]. A current event contributes the estimator weight
$$
 \frac{|\mathbf r|^2}{24q^2} h(u),\quad
 \int_0^1 h(u)\,du=1,\quad \int_0^1 u^2h(u)\,du=\frac25 .
$$
Indeed integrating against $A+B u^2$ gives exactly the required bracket. The weight includes the momentum factor on each event. No species inference is needed at fixed charge magnitude. Empty launches contribute zero. Correct the actual measured yield for source strength, flux, detector response and bin width. Dividing by accepted events instead would spoil the absolute prediction.

The continuous choice $h=3(1+u^2)/4$ works. To minimize the largest absolute event weight over nonnegative h at fixed recoil and charge, choose
$$
 h_*(u)=\frac{\mathbf 1_{u\ge a}}{1-a},\qquad
 a=\frac{\sqrt{9/5}-1}{2}=.1708203932\ldots
$$
because $(1+a+a^2)/3=2/5$. For any competitor bounded by the same maximum $1/(1-a)$, $(u^2-a^2)(h_*-h)\ge0$ pointwise. The two integral constraints force this product to vanish almost everywhere. Hence this is the unique minimum peak weight up to null sets. This does not establish minimum variance. Zero acceptance above $u=.6$ precludes any positive reconstruction since $u^2\le.36<.4$. Signed extrapolation is still possible within the assumed angular family, at a noise cost.

The binary gate keeps 99.50% of scalar and 74.63% of massless Dirac current events. A true threshold shift ±.005 with the nominal normalization changes the pure scalar result by at most .046% and the massless Dirac result by at most .977%. Detector smearing and polarization impurity require their own calibration. The program integrates the cut region with a fresh angular variable. The remaining azimuth is redundant by axial symmetry of the spin-summed x current.

## Checks and limits

For the two independent species $m_S=1,m_D=1.7$, unit charge magnitude, the following are absolute Wightman values. The last column intentionally removes the interference contribution in the two-polarization estimator.

|$\sqrt s$|Current|Direct shear|Binary gate|Omit interference|
|---:|---:|---:|---:|---:|
|2.5|.01790493|.00201430|.00201430|.00100715|
|3.5|.31680812|.04354206|.04354206|.02509679|
|5|1.45255270|.90923497|.90923497|.86304765|
|10|6.52499744|23.80963611|23.80963611|25.69347604|

Both 4×8 and 8×16 polar and azimuthal grids agree within $10^{-10}$, including reversing charge sign. The code constructs the separate derivative terms and spinors explicitly. It is a check of the vertex convention and integration within the same theory. Four massless unit-charge complex scalars and one massless Dirac species have equal total current spectrum at **all** energies, but the latter gives only ¾ of the shear. The gate distinguishes them. Neutral emitters, arbitrary Pauli couplings, curvature-dependent tensor interactions and independent strong form factors defeat the unrestricted claim. No zero-momentum Einstein subtraction follows from any of these cuts. A rest frame, frequency preparation, absolute source coupling, momentum scale and axes are inputs. Neither time nor distance emerges in the calculation. A fundamental metric with matching records is allowed.
