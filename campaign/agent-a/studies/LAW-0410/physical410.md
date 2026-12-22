# Independent physical review · LAW-0410

I was given the proposed polynomial and the two Yukawa tensors. I used the LAW-0408 gauge and LAW-0409 Goldstone conventions, with no numerical running or fit. Three separate questions arise. The single growing contact can disappear. That cancellation does not select a mixing angle. A second, purely spectral obstruction tests whether the proposed Yukawa rule is possible at **any** real angle.

## Local action

Use canonical complex fields, $\widetilde h=i\sigma_2 h^*$ and $\widetilde\Phi=\sigma_2\Phi^*\sigma_2$. For $\Phi=(\widetilde h_1,h_2)$ this gives $\widetilde\Phi=(\widetilde h_2,h_1)$. Both transform as $L\Phi R^\dagger$ by pseudoreality. The triplet transforms by right conjugation and its $B-L$ phase. Thus the Frobenius norm is gauge invariant and nonnegative. With $\Delta_0=v E_{21}$ and real $x$, put
$$
q=\sqrt{1+x^2},\quad h=(h_1+xh_2)/q,\quad S=(h_2-xh_1)/q,\quad
c=(1-x^2)/q^2,\quad b=2x/q^2.
$$
These are canonical doublets. Then
$$
T=(\Phi-x\widetilde\Phi)/q=(c\widetilde h-b\widetilde S,S),\quad
V_{\rm mix}(\Delta_0)=M^2 S^\dagger S,\qquad M=\kappa g_R v.
$$
The Hessian at $\Phi=0$ therefore adds four heavy real components and four zero eigenvalues in the bidoublet, with no mixed Hessian into triplet fluctuations. This is only semidefinite. Positive triplet radial and doubly charged curvatures, light mass and stabilizing quartics require their own terms. For example $\lambda(\operatorname{Tr}\Delta^\dagger\Delta-v^2)^2+\rho|\operatorname{Tr}\Delta^2|^2$ with both coefficients positive fixes the triplet length and forces rank one. The neutral radial mass squared is $4\lambda v^2$ and the complex doubly charged mass squared is $4\rho v^2$ by expansion in $\Delta_{21}=v+(r+iG^0)/\sqrt2$, $\Delta_{12}=\delta^{++}$. The common choice $\lambda=\rho=\kappa^2 g_R^2/4$ suffices here. A positive small common bidoublet mass shifts both eigenvalues by the same amount. These are local 3221 checks. Matching a full renormalizable Spin(10) potential and maintaining stability along the entire flow remain open.

## Where the growing amplitude goes

Write the quark vertex in columns as $(U\widetilde h+U'\widetilde S,Dh+D'S)$, suppressing spinors. Then
$$
U=(H+xA)/q,\quad D=(A+xH)/q,\qquad
U'=(A-xH)/q,\quad D'=(H-xA)/q.
$$
Exactly
$$
cD'=U-bD,\qquad cU'=D-bU.
$$
These identities require neither the family symmetry nor the special value of $x$. At $x=\pm1$ both right sides vanish, so no division by $c$ is needed.

Take $R_{12}=z,\ R_{21}=-z^*$ at first order about the identity. Along its orbit $\Delta\Delta^\dagger/v^2=P_2+zE_{12}+z^*E_{21}+O(|z|^2)$. The kinetic norm fixes the complex charged Goldstone $G=\sqrt2 v z$. The potential adds
$$
M^2 c(z S^\dagger\widetilde h+\mathrm{h.c.})
$$
since $S^\dagger\widetilde S=0$. Eliminating $S$ algebraically gives $S=-cz\widetilde h$, $\widetilde S=cz^*h$ to linear order. The two contact columns are therefore $(z^*(D-bU)h,-z(U-bD)\widetilde h)$. The light doublet rotates too, accounting for $b$.

Restoring the kinetic term multiplies each contact amplitude by
$$
\frac{M^2}{M^2-\hat s}=1+\frac{\hat s}{M^2-\hat s}
$$
for an annihilation channel of positive timelike invariant $\hat s$, or the corresponding crossed invariant. In linear fields the two terms are a decomposition of **one** exchange, not additional diagrams. For instance shifting to $S'=S+cz\widetilde h$ generates the first term from the Yukawa and the second from the derivative mixing. Thus the nominal spinor growth $\sqrt{\hat s}/v$ becomes $M^2/(v\sqrt{\hat s})$ at high energy, away from the pole and at fixed angle. Near the pole a width and consistent coupled-channel treatment are needed. For a longitudinal vector the Goldstone comparison requires energy well above its mass. At $\kappa=1$ there is no wide window $M_{W_R}\ll E\ll M$ for testing the contact approximation with real longitudinal vectors. This tree identity removes the LAW-0409 obstruction in this channel only.

## An independent obstruction using second minors

Use $P=H/q=P^T$, $B=A/q=-B^T$ and charged Yukawas $U=P+xB$, $D=xP+B$, $E=xP-3B$ at one scale, with arbitrary complex entries. Let $T_Y=\sum y_i^2$ and $C_Y=(\sum_{i<j} y_i^2 y_j^2)^{1/2}$ for the singular values of $Y$. If $B_{ij}=\epsilon_{ijk}w_k$, then $BB^\dagger=|w|^2 I-w^*w^T$. The singular values are $(a,a,0)$ for $a=\|w\|$. Orthogonality of symmetric and skew tensors gives
$$
a^2=(T_E-T_D)/16,\qquad C_B=a^2.
$$
The second compound $\wedge^2Y$ is the matrix of all two-by-two minors, with Frobenius norm $C_Y$ by SVD. Define $\mathrm{sym}\,F=(F+F^T)/2$ using transpose, **without complex conjugation**. Transposition flips the skew term, so averaging cancels all mixed minors. Consequently
$$
\mathrm{sym}\left(\wedge^2 D-x^2\wedge^2 U\right)=(1-x^4)\wedge^2 B,\qquad
|1-x^4|\,\frac{T_E-T_D}{16}\le C_D+x^2 C_U.
$$
For any real $x$, Weyl's singular-value inequality gives $y_t-y_c\le2\|P\|_2$ since the two large singular values of $xB$ coincide. Also $|x|\|P\|_2=\|\mathrm{sym}\,D\|_2\le y_b$. Therefore if $r=2y_b/(y_t-y_c)<1$ and $T_E\ge T_D$, a necessary condition for **every** $x$ is
$$
(1-r^4)(T_E-T_D)\le16(C_D+r^2 C_U).
$$
This uses no CKM or neutrino information. A failure excludes the simultaneous texture at matching, including arbitrary real choices of the scalar angle. It does not exclude a relation imposed only at $M_U$ with nonuniversal corrections before $M_I$.

## Prior art, protection and equal-calibration rivals

[Babu, Pati and Wilczek, Eqs. 14–15](https://arxiv.org/pdf/hep-ph/9812538#page=9) already use $10_H\,45_H$ in the 120 channel, yielding a skew family tensor with lepton Clebsch −3 for the $B-L$ orientation. Their extra operator affects the down sector. Here using the conjugate complex vector for this channel, dropping other couplings and locking the scalar orientation are additional assumptions. The color and weak components need separate matching. The 120 contraction alone does not fix scalar-mediated proton decay.

The [general left-right potential, Appendix](https://arxiv.org/pdf/1604.06987#page=7) illustrates the independent invariants. Gauge invariance allows a common bidoublet mass, a determinant bilinear and independent quartics. A complex 10 also permits an independent symmetric conjugate Yukawa without an extra selection rule. No specified symmetry protects the rank-one square, sets its rotation by $M_U/M_{\rm Pl}$, or locks its coefficient to the gauge coupling. An approximate charge could suppress some mixing terms, subject to the transformation of the conjugate Yukawa and adjoint spurion. It would still need to fix their relative coefficients. Running generally distinguishes leptons from quarks and left from right. Applying this texture at the lower scale is a new boundary assumption. General nonsymmetric $U,D,E$ also invalidate automatic Takagi alignment in the old electron proton formula.

Two independent controls isolate the ambiguity.

* Hold the entire tree spectrum, quark and lepton couplings and Goldstone amplitude fixed. Add $\epsilon(\mathrm{Tr}\Delta^\dagger\Delta-v^2)\mathrm{Tr}\Phi^\dagger\Phi$. The extra term has zero Hessian there and is constant along a triplet orbit at fixed $\Phi$. It changes the radial coupling to $h^\dagger h$ by $\sqrt2\epsilon v$. With a stabilizer $\lambda_h(\mathrm{Tr}\Phi^\dagger\Phi)^2$, $|\epsilon|<2\sqrt{\lambda\lambda_h}$ suffices for positivity by completing the square. A radial decay or threshold shift to the light quartic separates it. This costs one real coefficient.
* At 3221 allow general independent tensors for each quark or lepton pair. For any real $r\ne\pm1$ substitute $x\to r$ in the potential and choose $H_r=\sqrt{1+r^2}(U-rD)/(1-r^2)$ and $A_r=\sqrt{1+r^2}(D-rU)/(1-r^2)$, separately for each pair. All light Dirac matrices, gauge masses and the tree heavy mass are unchanged. The heavy down coupling becomes $[(1+r^2)U-2rD]/(1-r^2)$ and generally changes. The exchange cancellation persists. This rival relaxes the symmetric, skew and Clebsch assumptions and thus costs flavor structure. Heavy-doublet production or its four-fermion coefficients can distinguish the choices. The angle is not selected by the cancellation.
