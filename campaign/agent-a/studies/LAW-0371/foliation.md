# What a preferred foliation predicts for a moving source

[Exact rational checks](foliation.py) · [Results](foliation.log) · [Static definitions](../LAW-0370/stationary.md)

This independent completion audit starts from the target $b=2f$, $H=f$ and the proposed khronometric model. The co-moving calculation is a reconstruction of known preferred-frame parameters. The direct clock coupling and unequal tensor speed are exploratory attacks. The calculation uses the metric model without the endpoint integration or its scores. It tests the consequences of the match and cannot establish the match microscopically.

## Additional assumptions and static match

Use a timelike scalar T with reparametrization symmetry under monotone increasing relabelings. Its normalized future normal is $u_\mu=-\partial_\mu T/\sqrt{-\partial T\cdot\partial T}$. In coordinates $t=T$ use the nonprojectable lapse $N(t,\mathbf x)$ and signature $-+++$. Add to minimally coupled metric matter the two-derivative action

$$
 S_g=\frac f2\int dt\,d^3x\,N\sqrt{g_3}
 [R_3+A K_{ij}K^{ij}-(1+\lambda)K^2+a\,D_i\log N D^i\log N] .
$$

Here $A=1-\beta$, $K_{ij}=(\dot g_{ij}-D_iN_j-D_jN_i)/(2N)$, $a$ denotes the coupling usually written α, and λ controls expansion. It is independent of any timing interpolation. We set the homogeneous cosmological term to zero as a background choice. Matter speed is one. This is the known low-energy foliation theory, with the conventions in [Blas and Sanctuary](https://arxiv.org/abs/1105.5149) and the [review of GW tests](https://doi.org/10.1007/s41114-024-00054-9). It adds a preferred slicing and a dynamics for it. No endpoint clock alone entails this action. T can label leaves without supplying calibrated durations.

At quadratic order write $N=1+n$, scalar spatial metric $g_{ij}=e^{2\zeta}\delta_{ij}$, shift $N_i=\partial_i B+V_i$ with transverse V, and add the traceless transverse tensor separately. The static scalar gradients are $f[(\nabla\zeta)^2+2\nabla n\cdot\nabla\zeta+a(\nabla n)^2/2]$. Use $n=\phi$, $\zeta=u+\phi$ in the linear optical variables. The transverse shift contributes $fA|\mathrm{curl}\,V|^2/4$. The scalar shift is constrained. A conserved stationary source has no longitudinal current, so for $\beta+\lambda\ne0$ this shift vanishes with decay at infinity. This matches the projected response, without asserting that the foliation action in a fixed slicing is invariant under arbitrary tilt of the slicing.

$$
 b=2f,\quad c=f(3+a/2),\quad H=fA,\quad
 \gamma=1,\quad m=a/4,\quad E=1-a/2,\quad \mathcal D=E/A .
$$

The bare $G_*=1/(8\pi f)$ and measured $G_N=G_*/E$ require a normalization. For spatially flat homogeneous expansion with the clock along the cosmological fluid, $K_{ij}=H_{\rm cosm}g_{ij}$ and the homogeneous kinetic term inside the brackets is $-3Q H_{\rm cosm}^2$, $Q=2+\beta+3\lambda$. Vary the lapse before setting it to unity. The Friedmann coupling for the same energy density is $G_{\rm cosm}/G_N=(2-a)/Q$. This test retains any vacuum energy and assumes the same coefficients locally and cosmologically. It gives no dark abundance.

## Eliminate the constraints first

Let $r,j,U$ be energy density, momentum density and spatial stress, $s=\mathrm{tr}\,U$, $q=|\mathbf q|>0$, $z=\omega^2/q^2$, $L=\beta+\lambda$, $\chi=\Delta B$. Fields decay at spatial infinity. Choose retarded data for propagating perturbations. After integrating by parts, conservation reduces the scalar action per spatial mode to

$$
 \frac f2[-3Q\dot\zeta^2+2Q\dot\zeta\chi-L\chi^2+
 q^2(2\zeta^2+4n\zeta+an^2)]-nr+\zeta s-\chi\dot r/q^2.
$$

The constraints give $n=(r/(fq^2)-2\zeta)/a$ and $\chi=(Q\dot\zeta-\dot r/(fq^2))/L$. The source-free remainder is $f[AQ\dot\zeta^2/L-(2-a)q^2\zeta^2/a]$. Select $f,A,Q,L>0$ and $0<a<2$ for positive tensor kinetic energy, positive Friedmann coupling, scalar kinetic energy and gradient stability. The tensor speed squared is $1/A$. The scalar speed squared is $v^2=(2-a)L/(aAQ)$. The cases $aL=0$ require a separate constraint analysis. In particular GR has its own gauge reduction. No strong-coupling scale is established by taking a limit of these formulae.

Put $M=(2-a)/a-AQz/L$. In units of $1/(4fq^2)$ the quadratic exchange of two conserved sources, displayed as a quadratic form to polarize, has terms

$$
 \begin{aligned}
 P_S &=(-2/a+2z/L)r^2+[s+(2/a-Qz/L)r]^2/M,\\
 P_V &=-4(j^2-zr^2)/A,\\
 P_T &=\frac{2}{1-Az}\left[U:U-2zj^2+z^2 r^2-\frac{(s-zr)^2}{2}\right].
 \end{aligned}
$$

The last line is the transverse traceless projection using $q_i U_{ij}=\omega j_j$ and $q_i j_i=\omega r$. Use the retarded prescription on the inverse mode operators after deriving the rational symbol. Define
$h=(a-2\beta)/(aA)$ and
$X_A=U:U-s^2/2-2j^2/A+rs/A+r^2/(2A^2)$.
The scalar square has bracket $s+(h+M/A)r$. Expansion cancels the longitudinal terms and gives

$$
 \frac{P_S+P_V+P_T}{q^2}
 =\frac{2X_A}{q^2-A\omega^2}
 +\frac{a}{2-a}\frac{(s+h r)^2}{q^2-\omega^2/v^2}
 -\frac{2\beta^2}{aA^2}\frac{r^2}{q^2}.
$$

The first pole has a nonnegative transverse traceless numerator on its shell. The second has a nonnegative square. For $A=1$ these are the only terms. The dust-normalized kernel then consists of the Einstein exchange weighted by $1-a/2$ and the scalar $(s+r)^2$ weighted by $a/2$. Compact sources communicate on the two retarded cones. In this linear massless model both contributions settle once a stationary conserved configuration has persisted over the maximum relevant travel time. For $0<v\le1$ both cones lie within the matter cone. A slower mode can face gravitational Cherenkov constraints if extended to radiating particles and energies. This test alone says nothing about ultraviolet validity.

**Spacelike check.** For $\beta\ne0$ there is also an instantaneous piece. A compact symmetric test field $e_{ij}$ yields a conserved source
$r=\partial_i\partial_j e_{ij}$, $j_i=-\partial_t\partial_j e_{ij}$, $U_{ij}=\partial_t^2 e_{ij}$.
Use two smoothed localized $e_{33}$ profiles aligned on axis 3, separated by R. Choose overlapping time windows shorter than the minimum gap divided by the largest of the two speeds and one. Neither propagating pole reaches the partner. The instantaneous cross term differentiates $1/(4\pi R)$ four times along the axis, giving $24/(4\pi R^5)$ for point profiles and nonzero overlap for sufficiently narrow smooth profiles. These signed variations can be small against pre-existing positive baselines. Their microscopic preparation is open. Within the continuum model, silence at every such pair forces $H=f$ independently of the tensor-speed postulate. This is a statement about a linear stress response, without a general proof of nonlinear microcausality. Compact windows have unbounded Fourier support. A low-energy truncation alone cannot predict an exact front of a microscopic theory.

**Can a clock read the preferred field directly?** Add a weak polarization coupling $\int\sqrt{-g}\,J^\mu u^\nu\nabla_\nu u_\mu$. In a flat stationary reference the linear vertex is $J^i\partial_i n$, or $-nR$ with $R=\partial_i J^i$. This extra coupling introduces independent probes of the acceleration of the normal. They source the clock equation as well as the metric. No conserved shift source accompanies this vertex. Its self exchange times $4f$ is
$[-2/a+4/(a^2M)] R^2/q^2$.
Even at $\beta=0$ the first term couples separated simultaneous dipoles through two derivatives of $1/(4\pi R)$. The same Green function calculation now fails the silence test. The test specifies an external linear source. A complete matter device including its backreaction is still needed. It limits simple direct readout of the field through this coupling. It does not rule out ordinary metric clocks. Instantaneous interactions in the wider theory were discussed in [Blas, Pujolàs and Sibiryakov, §5.3](https://arxiv.org/abs/1007.3503) and [Blas and Sibiryakov](https://doi.org/10.1103/PhysRevD.84.124043). No priority claim is made.

## Moving dust and a cosmological check

Boost two weak bodies together at velocity w through the preferred frame. Evaluate the exchange per unit rest time using matter Lorentz coordinates for source and detector. At rest momentum $\mathbf p$, the transferred energy there is zero. In the preferred frame $q^2=p^2+\Gamma^2(\mathbf w\cdot\mathbf p)^2$, $\omega^2=\Gamma^2(\mathbf w\cdot\mathbf p)^2$, with $\Gamma=(1-w^2)^{-1/2}$. The four-dimensional volume is invariant. Factoring out the common rest density gives $(r,j,U)=\Gamma^2(1,\mathbf w,\mathbf w\mathbf w)$. With $x=(\mathbf w\cdot\mathbf p)^2/p^2$, divide by the rest kernel $2/[(2-a)p^2]$. To second order, the result is $1+I w^2+J x$ with

$$
 I=4-2(2-a)/A,\qquad
 J=\frac{2-a}{2}\left[\frac{2}{L}-\frac{4Q}{L(2-a)}+
 \frac{4AQ}{L(2-a)^2}+\frac4A\right]-1 .
$$

The $-1$ is the expansion of $p^2/q^2$. The inverse transform of $x/p^2$ at separation direction $\hat R$ divided by that of $1/p^2$ is $[w^2-(\mathbf w\cdot\hat R)^2]/2$, from differentiating $-R/(8\pi)$. In the conservative preferred-frame convention this gives

$$
 \alpha_1=-2I=-4(a-2\beta)/A=8(\mathcal D-1),\qquad
 \alpha_2=J=\frac{a-2\beta}{2A}\left(\frac{h}{v^2}-1\right).
$$

These recover [Blas and Sanctuary, Eq. 46](https://arxiv.org/pdf/1105.5149) without inserting a frame-dragging formula into the motion calculation. The derivation is first order in the gravitational interaction and uses weak, unscreened sources. [Moving black holes](https://doi.org/10.1103/PhysRevD.111.044042) require separate strong-field dynamics.

With $\beta=0$, $\alpha_1=-4a=-16m$ and $\alpha_2=a(v^{-2}-1)/2$. A common scalar and matter speed fixes $\lambda=a/(1-2a)$ on $0<a<1/2$. It follows that

$$
 \alpha_2=0,\qquad
 \frac{G_{\rm cosm}}{G_N}=1-2a=1+\alpha_1/2 .
$$

This is conditional on an extra common-speed rule. Otherwise λ is an independent input. Homogeneous expansion and moving-body anisotropy can therefore discriminate models with identical stationary responses.

## Exact controls and observational scope

[Independent Python calculation](foliation.py) inverts the real three-variable Hessian using fractions. For unit momentum it checks 64 signed stress choices at five frequencies for each of six parameter sets. [All 1920 checks and 30 direct probes](foliation.log) match. This is deterministic verification of the rational formula, without a new measurement.

* At $a=1/8$, $\beta=1/16$, $\lambda=1/8$, both preferred parameters vanish but the instantaneous coefficient is $-16/225$. The example fails the tensor-speed requirement as well. Preferred parameters alone can miss a causal problem.
* At $a=10^{-5}$, $\beta=0$, $\lambda=1/99998$, the common-speed branch gives $\alpha_1=-40$ ppm, $\alpha_2=0$ and $G_{\rm cosm}/G_N=.99998$. A slower rival $\lambda=1/399998$ keeps the stationary readings and $\alpha_1$ but gives $\alpha_2=3/199999$, about 15 ppm.
* The [2026 LAGEOS study](https://doi.org/10.1103/v88p-965w) uses a cosmic microwave background rest frame. The [detailed analysis, Appendix B](https://arxiv.org/pdf/2602.00867) reports 95% absolute limits 62 and 43 ppm in two reductions. On the common-speed branch the smaller limit translates to $m<2.6875\times10^{-6}$. Keep this published absolute screen distinct from the signed comparison. The respective central estimates are +20 and +10 ppm with statistical errors 30 and 20 ppm and estimated systematic error 7.7 ppm. For example, −40 ppm lies 1.94 and 2.33 errors away in a simple quadrature calculation. The reductions share data. Do not multiply these diagnostics or treat them as a likelihood. The [planetary perihelion analysis](https://arxiv.org/abs/1210.3026) suggests a tighter 6 ppm bound on the magnitude of $\alpha_1$, subject to the caveats about fitting omitted forces in the detailed LAGEOS discussion near Eq. 28. The same discussion questions the robustness of the solar alignment argument for $\alpha_2$. [Strong-field pulsar bounds](https://arxiv.org/abs/1311.7144) on hatted parameters need an additional transfer calculation.

The most consequential open test is whether the same matter dynamics can realize the inferred preferred clock and closing speed while preserving the cancellation for operationally readable sources. No elapsed time, absolute length or value of ℏ is generated by specifying these field equations.
