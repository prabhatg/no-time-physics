# Tensor radiation in the fermion channel

[Forecast](tensorplan.md) · [Independent polarization sum](tensor.py) · [Results](tensor.log) · [Scalar comparison](ferm.md)

Take the same rest-frame parent and Yukawa vertex, replacing the emitted scalar by a massless spin-two quantum. Use +−−− and couple a canonical tensor to the Hilbert stress with magnitude $g_T=\sqrt{8\pi G_N}=1/M_{\rm Pl,red}$. The two real transverse traceless spatial polarization tensors each have squared norm one. If a model changes the tensor residue relative to Newton calibration, replace $g_T^2$ by that residue times $8\pi G_N$. Distinct unobserved tensor and scalar particles contribute incoherently.

Use M as the unit of momentum, $P=(1,0,0,0)$ for the parent, p,q for fermions of equal mass $\mu=m/M$ and k for the tensor. Set
$$
 s=2p\cdot k,\quad t=2q\cdot k,\quad w=s+t=2k^0,\quad u=1-w,\quad z=st/w^2,\quad Y=uz-\mu^2.
$$
Thus s,t are the **subtracted** virtualities when the fermion is massive. Along k the longitudinal component of p is $p^0-s/w$ and $p^0=(1-t)/2$. Its transverse momentum squared equals Y. The physical support is $0<w<1-4\mu^2$, $\mu^2/u\le z\le1/4$.

## Spin and polarization calculation

For a real polarization e let $D=p^i e_{ij}p^j$, $V=\gamma^i e_{ij}p^j$. The parent leg has zero contraction because its spatial momentum vanishes. The contact is pure trace and also vanishes. The fermion vertex is $\gamma^i e_{ij}(a+b)^j/2$ between directed momenta a,b. On the first leg $r=p+k$ gives $V(\not r+\mu)/s$. On the other leg $h=q+k$ gives $(-\not h+\mu)V/t$ since $e\mathbf q=-e\mathbf p$. Applying the free spinor equations and $\{V,\not k\}=0$ leaves, between external spinors and up to a common sign,
$$
 A_e=(1/s+1/t)(2D+V\not k).
$$
The spin-summed square divided by two is
$$
 \tfrac12\operatorname{tr}[(\not p+\mu)A_e(\not q-\mu)\bar A_e]
 = (w/st)^2 [4D^2(u-4\mu^2)+4D^2w+st|e\mathbf p|^2] .
$$
Here $\bar A_e=\gamma^0 A_e^\dagger\gamma^0$. The middle term is the interference. For transverse axes a,b choose $e_+=(aa-bb)/\sqrt2$ and $e_\times=(ab+ba)/\sqrt2$. The sums over polarizations give $\sum D^2=Y^2/2$ and $\sum|e\mathbf p|^2=Y$. No initial-state spin average is needed.

Normalize with **massless** $\Gamma_0=y^2 M/(8\pi)$ and $G_T=g_T^2 M^2/(16\pi^2)$. The invariant phase space is still flat in s,t within its physical region. The result is
$$
 R_T=\frac{1}{\Gamma_0 G_T}\frac{d\Gamma_T}{ds\,dt},\qquad
 \boxed{z^2R_T=\frac{2(1-4\mu^2)}{w^2}(uz-\mu^2)^2+z(uz-\mu^2)} .
$$
For a normalization using the massive Born width divide this answer by $(1-4\mu^2)^{3/2}$. In the massless case $R_T=u(1+u^2)/w^2$. The full tensor result is constant in z at fixed w in the original density. After multiplying by z² **only z² remains**. A nonzero mass introduces a constant coefficient $2(1-4\mu^2)\mu^4/w^2$ and a linear coefficient $-\mu^2[1+4(1-4\mu^2)u/w^2]$. There is no quartic term. A filter rejecting only z² and z cannot remove the finite-mass constant. The z=0 intercept then requires extrapolation outside kinematic support. When binning in $f=s/w$, use $ds\,dt=w\,dw\,df$. Folding both branches to z gives the Jacobian $2w/\sqrt{1-4z}$ multiplying the symmetric density. Raw z bin counts are not themselves polynomial.

## Literature and checks

This agrees with [Barman, Bernal, Xu and Zapata, arXiv:2301.11345v4, Appendix B.2](https://arxiv.org/pdf/2301.11345#page=19), Eq. B.35 after dividing out the couplings, restoring M and using the spin trace divided by two. I derived the massless reduction before reading the paper and the finite-mass extension after reading it. For μ=0 integration over $0<s<w$ gives $u(1+u^2)/w$ per dw in the stated units. This matches Eq. B.36 with their energy fraction $x=w/2$.

The numerical check uses full four-component spin sums with the original unreduced vertices at 108 settings including a rotated transverse basis. It compares the result to the compact expression and a separate transcription of B.35. All pass the 10⁻¹⁰ relative threshold. The integrated massless spectra at w=.2,.5,.8 also match B.36 within that tolerance. At w=.5 the weighted massless tensor density is $2.5z^2$, while μ=.08 gives $.000319291392-.05628928z+2.4488z^2$. Polynomial interpolation checks all five coefficients through degree four within 10⁻⁹ absolute. These are tree-level predictions for finite kinematic bins, with no detector response, resolution, backgrounds or inclusive infrared cancellation derived.
