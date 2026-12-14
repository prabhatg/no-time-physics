# Four-dimensional tests

## Frozen conversion test

Reduce the third transverse direction on an isometric circle. Use zero KK momentum for the waves and a wavelength well above both compactification scales. Keep zero modes unstabilized and take the incident tensor free of scalar contamination. The four-dimensional gravity sector is dynamical. This is a leading classical reduction of the chosen 5D action. Extra quantum thresholds from the new circle have not been matched.

In Einstein frame put $ds_5^2=e^{-\phi/\sqrt3}ds_4^2+e^{2\phi/\sqrt3}(dz+A_{\rm KK})^2$ with canonical radion φ and background φ set to zero by the reference radius. Set $T_{3i}=0$ and $T_\perp=\left(\begin{smallmatrix}p&q\\q&-p\end{smallmatrix}\right)$, using q here for the cross component. The 5D cubic invariant vanishes. In the $(+,\times)$ tensor basis take scalar pairs $(-\phi,A^0_3)$ and $(\chi,B_3)$. The first sign follows from $h_{33}=2\delta\phi/\sqrt3$. These are a radion, a graviphoton Wilson scalar, a shape fluctuation and its Wilson scalar. The CY volume belongs to a different multiplet.

The off-diagonal tensor-to-scalar blocks, written with tensor rows, are

$$B_g=2T_\perp/\sqrt3,\qquad B_m=\sqrt{3b}\,B_g\,\mathrm{diag}(-1,1).$$

All tensor-to-4D-vector entries vanish. A helicity ±2 tide acting on helicity ±2 gives 0 or ±4, excluding ±1. The [full matrix check](circle.py) uses arbitrary p and q. The two independent scalar pairs each give equal row norms and orthogonal rows. Two linear scalar combinations have zero overlap. The other two give shifts $\pm2\sqrt{(p^2+q^2)(1+3b)/3}$ each twice within this six-state block. Separately, the vector block carries two more copies of each sign and two zeros. Omit the extra vector multiplet at $n_V=0$.

An independent reduction for constant scalar coefficients gives $\sqrt{-g_5}\,\mathrm{GB}_5\to\sqrt{-g_4}e^{\phi/\sqrt3}\mathrm{GB}_4$ in the pure metric term. Its logarithmic gradient $(1/\sqrt3,\rho_a)$ recovers the plus amplitude ratio. For a general 4D parity-even and parity-odd curvature pair normalized to the same tensor strength, write the canonical scalar-gradient matrix as J. The block is proportional to $T_\perp J$. Equal singular values require $JJ^T\propto I$ for a nonzero tide. Real and imaginary parts of a holomorphic coupling in conformally flat scalar coordinates satisfy this by Cauchy–Riemann. Unequal slopes diag(1,2) give power eigenvalues in ratio 1:4. This is a structural check, with no assumed identification of these scalars as a specific string axiodilaton.

For fixed axes in a parallel frame, canonical flux proportional to squared amplitude, common focusing removed, incident unit tensor flux and nonzero conversion, the **ratio** is

$$F=\frac{\text{converted flux in shape and matter Wilson scalars}}
{\text{converted flux in radion and graviphoton Wilson scalar}}=3b.$$

This is also the ratio of weak-pulse conversion coefficients for either incident polarization. The common phase, frequency, pulse integral and α cancel. It is undefined for a null denominator. At 2:1 on the bicubic, F=1/14 means one part in **15 of the total converted flux**, independent of input polarization. A mismatch between polarizations or with the shape inferred independently from charged masses rejects this leading model subject to control of higher orders. Physically identifying the pairs is essential because massless scalar directions can be rotated.

## Exploratory charged readout after the freeze

Can the charge lattice fix the axes and sign which an intensity loses? Use a generic smooth bicubic. Lines of degree (1,0) are zeros on the dual plane times the second plane of a section of $\mathrm{Sym}^3 S^*\otimes\mathcal O(3)$, with S the tautological two-plane. For roots a,b of $S^*$ the four roots before twisting are $3a,2a+b,a+2b,3b$. In their twisted product the coefficient of the second hyperplane squared is $9[11(a+b)^2+10ab]$. Since $c_1(S^*)=H,c_2(S^*)=H^2$ this integrates to **189**. The restriction is globally generated and a generic equation gives isolated transverse zeros. Interchange factors for the other 189.

Wrap M2 probes on these two labeled line classes. [Dedushenko and Witten, Eqs. 2.74, 4.4](https://arxiv.org/pdf/1411.7108) give the BPS mass and KK reduction. Up to common units, at zero holonomy with $\sigma=\phi/\sqrt3$,

$$m_i=e^{-\sigma/2}h_i,\qquad m_{\rm KK}\propto e^{-3\sigma/2},\qquad
m_*=[m_1m_2(m_1+m_2)]^{1/3}.$$

Here $h_i$ denotes the ith **component** of the normalized Kähler vector, with zero circle momentum on both wrapped probes. A pure KK probe sets the second scale. The reference is constructed from the two masses and uses $h_1 h_2(h_1+h_2)=2/3$. Hence $\delta\ln(m_{\rm KK}/m_*)=-\delta\sigma$. A common change of mass units cancels.

Prepare p only and a plus input. In the outgoing free region compare the same quadrature of the induced scalar wave relative to the no-input case. Since $\delta\chi^a/\delta\phi=\sqrt3\rho_a$, a fixed-volume representative $t=(x,y)^T$ changes by

$$\frac{\delta t}{\delta\phi}=\sqrt3\left(G(t)^{-1}-tt^T/3\right)\frac{(1,1)^T}{x+y}.$$

The projection subtracts the overall scale. Multiplying by the covector $(1/x,-1/y)$ and dividing by the KK response gives, with $D=x^2+xy+y^2$,

$$S=\frac{\delta\ln(m_1/m_2)}{\delta\ln(m_{\rm KK}/m_*)}
=-\frac{3(x-y)(x+y)}{2D},\qquad F=\frac{(x-y)^2}{2D},\qquad
S^2=3F(2-F).$$

At 2:1, $(F,S)=(1/14,-9/14)$. At 1:2 the slope changes sign with labels held fixed. Exchanging both charges and axes is a relabeling. The squared relation alone loses sign and is partly kinematic. The substantive prediction is the **signed response at independently measured $m_1/m_2$** and its transfer to both polarization channels. A rival which flips the scalar–curvature column and row while keeping the charged mass functions fixed preserves all eigenvalues and F, yet reverses S. Flipping every coupling to that scalar would just change coordinates.

**Failed extension.** If one line has circle momentum n then its squared mass is $e^{-\sigma}(h_i^2+n^2 e^{-2\sigma})$ in reference units. For (2,1) the zero-momentum derivatives of $\ln(m_i/m_{\rm KK})$ per σ are 9/7 and 9/14. Tune the first momentum term equal to its rest term at the background. Its derivative halves, the numerator vanishes and the same F accompanies S=0. [Output](circle.log)

These are local adiabatic sensitivities of heavy test probes in a slowly varying scalar field. They assume negligible probe backreaction, zero background Wilson lines and a nonzero radion quadrature. The probes lie outside the massless propagation sector. No feasible detector, persistent mass memory, astronomical bound or ordinary photon identification follows. The calculations use supplied Lorentzian evolution.
