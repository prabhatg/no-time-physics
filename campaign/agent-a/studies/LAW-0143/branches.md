# Coupled tidal spectrum

Take $ds^2=-2du\,dv+dx_i dx_i-T_{ij}(u)x_ix_jdu^2$ with real traceless symmetric T, $R_{uiuj}=T_{ij}$, $\epsilon^{uv123}=1$. Use a smooth vacuum sandwich wave and infinitesimal counterwave along dv. Constant moduli, no background gauge field or fermions. Einstein gravity is dynamical. Null curvature contractions and the antisymmetrized background RR source vanish, including the scalar source. Use a parallel frame on the axis before focusing. Work below the gravitational and compactification cutoffs with wavelengths short compared with curvature and profile scales. Order-reduce on the Einstein null quotient. Solve to first order in $|\alpha T|$ at four derivatives. No high-frequency roots of an untruncated fourth-order equation are retained.

Write $\tau^2=2\,\mathrm{tr}(T^2)/3$, $q=\mathrm{tr}(T^3)$. The correction is $4\alpha\mathcal M\partial_v^2$. For a normalized h basis use $\mathrm{tr}(H_i H_j)=2\delta_{ij}$. Index the first eight modes by $(A^0_k,H_j)$ as in [0142](../LAW-0142/gravity.md). Project the matter multiplets along $\rho$, giving $r=\sqrt b$ and four more fields $(B_k,\chi)$. If $n_V=0$ omit those fields altogether. All other columns vanish by [matching](compactification.md).

$$\mathcal M=\begin{pmatrix}M&rU\\rU^T&0\end{pmatrix},\quad
U=\begin{pmatrix}-\sqrt3 T&0\\ \sqrt3 X^T&-\mathrm{tr}(T H_j)\end{pmatrix},\quad
X_{kj}=-\epsilon^{ilk}T_{im}(H_j)_{lm}/\sqrt3.$$

M has diagonal blocks T and $H\mapsto[TH+HT]_0$ and upper right X. The scalar column follows from $2R\cdot\delta R/4$ with $\delta R_{vivj}=-\partial_v^2h_{ij}/2$. The mixed gauge column uses the cross coefficient once versus two variations for identical gauge fields. The CS column uses the ratio of the two topological couplings. In principal axes the cyclic $(A^0_k,h_{ij},B_k)$ block is

$$\begin{pmatrix}
t_k&-\Delta/\sqrt3&-\sqrt3 r t_k\\
-\Delta/\sqrt3&-t_k&-r\Delta\\
-\sqrt3 r t_k&-r\Delta&0
\end{pmatrix},\qquad\Delta=t_i-t_j.$$

For all five independent tidal components the [component contractions](spectrum.py) give

$$M^2=\tau^2 I_8,\quad U^TU=3\tau^2 I_4,\quad U^TMU=4q I_4.$$

Eliminate the first block of $zI-\mathcal M$ with $(zI-M)^{-1}=(zI+M)/(z^2-\tau^2)$. The denominator to power four cancels the determinant from the eight modes, hence by polynomial continuation even at the poles

$$\det(zI-\mathcal M)=\left[z^3-(1+3b)\tau^2 z-4bq\right]^4=P(z)^4.$$

Independent construction. On vector-spinors set $Q_{ij}=\sigma_i\sigma_j/3$, $P_s=I-Q$, $Y=T\otimes I_2$. Project $2P_sYP_s-\sqrt6 r(P_sYQ+QYP_s)$ in trace norm. Use $H_{ij}\sigma_j/2$, $i\sqrt3(P_s)_{ik}/2$, $\sigma_i/\sqrt6$, $i\sigma_i\sigma_k/\sqrt6$ for tensor, graviphoton, scalar and vector respectively. [Exact basis check](spectrum.log) fixes relative entries given the two reduced couplings. It independently tests the spin structure, while the action fixes the coupling ratio. Reversing just the gauge cross term at $b=1/42$, T = diag(1,2,−3) gives **twelve simple roots** instead of three fourfold ones.

## Degeneracies and inference

For nonzero T the discriminant of P is

$$(3b-2)^2(12b+1)\tau^6+243b^2(\tau^6-16q^2/9).$$

The parenthesis in the second term equals $16\prod_{i<j}(t_i-t_j)^2/27$. For $b>0$ and distinct tidal eigenvalues the roots are real and distinct. On $(-a,-a,2a)$ they are $-2a,a(1\pm\sqrt{1+12b})$ with a collision at $b=2/3$. At zero tide or zero coupling all physical shifts vanish.

| Conditions | Modes with nonzero correction | Zero multiplicity |
|---|---|---|
| $b=0$ or no matter vector | ±τ each four | $4(n_H+n_V)$ |
| generic $b>0,\ q\ne0$ | three roots each four | $4(n_H+n_V-1)$ |
| $b>0,\ q=0$ | $\pm\tau\sqrt{1+3b}$ each four | $4(n_H+n_V)$ |

Counts include hypers. A rotation of the internal shape basis cannot change them. The several cones are allowed. The test concerns their correlated positions and overlaps.

For three measured active shifts $\ell_i$ with a common unknown multiplicative calibration and nonzero q,

$$\frac{(\ell_1\ell_2\ell_3)^2}{(\sum_i\ell_i^2/2)^3}
\frac{\tau^6}{16q^2}=\frac{b^2}{(1+3b)^3}.$$

This follows from the product and quadratic symmetric function. Remove a common additive offset by centering the three distinct shifts. Only the tidal shape is needed. The right side increases up to $b=2/3$ then decreases. For the bicubic $b=(x-y)^2/[6(x^2+xy+y^2)]<1/6$ throughout the positive cone. The example 2:1 gives 14/30375. The statistic fails at q=0, including the [transverse circle](circle.md). [Checks](controls.log)
