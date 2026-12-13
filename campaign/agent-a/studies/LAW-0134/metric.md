# Study 1 · What the determinant fixes

Use a timelike four-dimensional world volume in a flat target of signature (−,+,…,+). Write $g_{ab}=\partial_a X\cdot\partial_b X$. In static gauge this is $\eta+T^{-1}\partial\phi\cdot\partial\phi$ in canonical scalar units. Let $T>0$ be a tension of mass dimension four in natural units, $\kappa=1/T$, $f=F/\sqrt T$ for one Abelian field, $M=g+f$. Work on the real regular branch $-\det M>0$, with affine embedding, constant field and no background spinor. The candidate matter action is

$$-T\int\sqrt{-\det M}\,d^4\sigma+
\int\sqrt{-\det G}\,\bar\psi(i\gamma^I E_I{}^a D_a-m)\psi\,d^4\sigma,\qquad
G=g-fg^{-1}f.$$

A constant subtraction in static gauge fixes the zero of the bulk energy. Coupling the Dirac tetrad E to G is a **separate choice**. The derivative of the fermionic action cannot modify the linearized bosonic equations at zero spinor. Backgrounds with matter, a dynamical metric, higher derivative terms and multiple noncommuting gauge fields are outside the proof. The cone result builds on [Gibbons and Herdeiro](https://arxiv.org/abs/hep-th/0008052). The following derivation makes the gauge quotient and the role of the spinor explicit.

## Principal symbol at arbitrary embedding rank

Set $Q=M^{-1}$, $S=(Q+Q^\top)/2$. Multiplication in both orders gives

$$G=M^\top g^{-1} M=M g^{-1}M^\top,\qquad S=G^{-1}=Q^\top g Q.$$

For example $GQ+GQ^\top=(M^\top+M)g^{-1}=2I$. Thus G has the same inertia as g. [Lean](Metric.lean) verifies this inverse algebra without commuting matrix factors, for any dimension under the listed algebraic hypotheses. Congruence and signature are analytical consequences.

Choose a constant orthonormal frame of spacelike normals to the affine sheet. A tangential displacement is a reparametrization with the corresponding Lie drag of the gauge potential. Removing it shifts the gauge fluctuation by a contraction with F up to a gradient. Keeping a tangential perturbation as an extra scalar would miscount modes. For a wave covector k, a normal displacement has no first-order effect on g. With scaled normal amplitudes u and potential a the perturbed matrix at principal order is

$$M(t)=M+t(ka^\top-ak^\top)+t^2 |u|^2 kk^\top.$$

Write $\alpha=k^\top Qk,\ \beta=k^\top Qa,\ \gamma=a^\top Qk,\ \delta=a^\top Qa$. The rank-two determinant lemma, using columns k and a, gives

$$\frac{\det M(t)}{\det M}=
(1+t\gamma+t^2|u|^2\alpha)(1-t\beta)
+t\alpha(t\delta+t^2|u|^2\beta)
=1+t(\gamma-\beta)+t^2[\alpha(\delta+|u|^2)-\beta\gamma].$$

The square-root coefficient of $t^2$ is therefore

$$\tfrac12\{\alpha (|u|^2+a^\top Sa)-(k^\top Sa)^2\}.$$

The scalar symbol is $\alpha I$. The gauge symbol is $\alpha S-(Sk)(Sk)^\top$. For nonzero k off the cone the only kernel vector direction is a pure gauge multiple of k. On the cone the constraint is $k^\top Sa=0$, leaving two physical polarizations after quotient. No truncation to the two invariants of a rank-two scalar gradient was needed. The perturbation has rank at most two **about a background of arbitrary allowed rank**.

With the stated tetrad, $\{\gamma^I,\gamma^J\}=2\eta^{IJ}$ gives $(\gamma^I E_I{}^a k_a)^2=\alpha I$. The mass and connection do not enter the principal part. An ordinary spinor coupled to g has a different cone in transverse magnetic propagation. For $B/\sqrt T=3/4$ the squared speeds are 1 versus 16/25. This resolves a conflict between §5 of the handoff, which says induced metric, and §7, which writes the open metric. Only the latter yields the proposed result. Minimal coupling to G alone also does not fix m or forbid field-dependent masses.

The [direct matrix evaluation](symbol.py) constructs g from nontrivial scalar gradients, inverts M, expands a four-by-four determinant independently, and checks the Clifford square and determinant over exact rationals and complex entries. [60 cases](symbols.csv) span ranks 0–4. The electric critical surface has no inverse. With Euclidean target and injective immersion replace the volume by a real Euclidean one. The congruence now gives a positive definite S, so there is no real nonzero characteristic k. This removes these propagating waves. Analytic continuation would supply an additional rule. Signature and a choice of future remain physical inputs even if the chart time is gauge.

## What lower-rank calibration cannot identify

Use the local g-orthonormal electric and magnetic components in units of $\sqrt T$. Add $\lambda T\sqrt{-g}(\mathbf e\cdot\mathbf b)^4$. This is parity even, covariant and Abelian gauge invariant. Rank ≤2 of F implies zero Pfaffian, hence all variations through second order vanish, also with scalar variations. Such tests cannot constrain λ.

On a parallel E,B background along z, write $A=1-e^2,\ C=1+b^2,\ v^2=A/C,\ R=12\lambda\sqrt{AC}\,e^2b^2$. For transverse momentum of magnitude one along x and electric perturbation $\omega(y,z)$ in the yz plane the Hessian, up to a common positive factor, has quadratic form

$$(\omega^2-v^2)(y^2+z^2/v^2)+R(ey+b\omega z)^2.$$

Its determinant has roots in $\omega^2$ at $v^2$ and $(v^2-Re^2)/(1+Rv^2 b^2)$. The fixed witness $e=3/5,b=3/4,\lambda=10/243$ gives **256/625 and 2335/6394** with positive kinetic and restoring matrices in the tested channel. [Direct differentiated determinant](symbol.log) · [solver witness](solver.log). This is local viability only. There is no stability or ultraviolet completion proof.

Thus even all pure magnetic calibrations can overlook a symmetry-preserving interaction. The first test for a general principle must include mixed fields with nonzero Pfaffian. The next [clock study](clocks.md) tests a stronger and logically different inference.
