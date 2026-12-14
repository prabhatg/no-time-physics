# Stronger test · two photon cones and a normal displacement

A symmetry that removes the difference between two photon velocities can leave both different from matter. The result below is a conditional selection argument within a local, derivative-free Abelian action. It complements the photon-only uniqueness literature, including [Russo and Townsend](https://arxiv.org/abs/2211.10689). No priority claim is made.

Assume $\sqrt{-g}\,U(S,P)$ is the whole leading action, with all bending dependence through the induced metric. Let $U(0,0)=-T$, $U_S(0,0)=1$, allow $U_P(0,0)=\theta$ and work near the regular vacuum. T is fixed by an independent bending or tension measurement. In an affine normal frame a single normal displacement Y changes the metric first at order $\partial_aY\partial_bY$. This leaves no linear scalar-gauge mixing. No background spinor, independent extrinsic-curvature operator, moduli-dependent mass or independent matter metric is included.

## A pressure test at pure magnetic bias

For $B_z^2=X=-2S$ and a wave along x, the normal quadratic Lagrangian is proportional to $-U\,Y_t^2+(U+XU_S)Y_x^2$. Variation of the background stress gives $\rho=-U,\ p_x=U+XU_S$ including tension. Thus

$$v_{\rm normal}^2=-p_x/\rho,\qquad v_y^2=1-XU_{SS}/U_S=dp_x/d\rho.$$

For the second expression take the parity-even magnetic slice, or a constant θ term. Equality for a continuum of biases requires $d(\rho p_x)=0$, so $\rho p_x=-T^2$. Equivalently $U_S^2+UU_{SS}=0$ and $U^2=T^2-2TS$ there. The other polarization requires $U_{PP}=U_S/T$ on that slice. The derivatives are along controlled static backgrounds. Vacuum subtraction without restoring the tension spoils the proposed measurement.

A loop correction $a S^2+bP^2$ produces a y squared-index change $2aX$ and a z change $2bX$ at leading order, while the normal index has **no** linear-in-X change at fixed T and charge. Its leading correction is $-\kappa a X^2$. For the matched hyper the gauge clocks both slow by a fraction $aX$ relative to the normal mode at fixed walls, before their own splitting appears. The pressure product becomes $-T^2-2TaS^2+\cdots$ (to first loop order). A mechanical test can therefore challenge the shared geometry without resolving a tiny photon polarization split.

## Beyond rank-two calibration

An extra $P^4$ interaction evades every pure magnetic Hessian test, as in [LAW-0134](../LAW-0134/metric.md). To address this failure require the scalar and both independent physical transverse polarizations to coincide on all sufficiently weak constant backgrounds. In a local orthonormal g frame take parallel E,B along z and transverse wave number one. This family realizes every pair of weak invariants. Put

$$A=U_S,\quad H=U-PU_P,\quad R=E^2+B^2,\quad
u=(-B,E)^\top,\quad v=(E,B)^\top,\quad K=\nabla^2_{S,P} U.$$

Let $w=\omega^2$. The second-order volume variation contributes H, since $\sqrt{-g}P$ is metric independent. The S variation contributes $A(E^2Y_t^2+B^2Y_x^2)/2$. The normal speed is therefore

$$w=(H+B^2 A)/(H-E^2 A).$$

The y,z photon perturbations have $(\delta S,\delta P)^\top=u\,a_y+\omega v\,a_z$. The constant $U_P$ term is topological in this local symbol. The longitudinal electric constraint decouples for this direction. The physical block is

$$A(w-1)I+[u,\omega v]^\top K[u,\omega v].$$

Two independent polarizations at the normal speed require the **entire block** to vanish. A repeated determinant root alone would not suffice. Since u,v are orthogonal of squared norm R, $u^\top K v=0$, and the two eigenvalues of K are $-A^2/(H-E^2A)$ and $-A^2/(H+B^2A)$. Inverting in this basis yields

$$\boxed{K^{-1}=-\frac1{A^2}
\begin{pmatrix}H&PA\\ PA&H-2SA\end{pmatrix}. $$

For R positive the derivation is algebraic. Continuity extends it to zero. For each ray $(S,P)=t(s,p)$ the triple $(U,U_S,U_P)$ has derivative $(sU_S+pU_P,K(s,p)^\top)$, with the latter two components understood as matrix times column. The boxed equation determines K smoothly near the vacuum since $T>0,\ A=1$ there. Ordinary differential equation uniqueness from $(-T,1,\theta)$ fixes this triple on each regular ray. Direct substitution of $-T\sqrt{1-2S/T-P^2/T^2}+\theta P$ solves the system, and the classical determinant gives sufficiency. This proves local rigidity with fixed normalization. The [symbolic check](geometry.py) verifies the matrix reduction and substitution. No continuation across a singular sheet is implied.

The linearized equation for a cone-preserving perturbation has zero initial data when T, charge and θ are fixed. Uniqueness again forces zero. Adjusting the tension or Maxwell normalization instead changes a measured input. A UV completion with independent mixed scalar operators could escape the theorem. For example a coefficient multiplying $(\partial Y)^2F^2$ changes the scalar normalization, and the anisotropic contraction $\partial_aY\,F^{ac}F^b{}_c\,\partial_bY$ changes its speed. Neither is fixed by a pure electromagnetic measurement if one relaxes the induced-metric premise.

## Transfer to energy exchange

Use a right-moving null pump $E_y=B_z=f(t-x)$, unit transverse area and incoming fluence $I=\int f^2du$ with $u=t-x,v=t+x$. Set $U=-T+S+a_{\rm tot}S^2+b_{\rm tot}P^2+\cdots$, ignoring constant θ. For a weak opposing probe the first invariant variations are $2f\partial_v A_y$ and $2f\partial_v A_z$ up to convention-dependent signs. The quadratic probe action contains $2A_u A_v+4a_{\rm tot} f^2 A_v^2$ in the y channel. Thus

$$\partial_v(\partial_u+2a_{\rm tot}f^2\partial_v)A_y=0,\quad
\Delta t_y=2a_{\rm tot}I,\qquad \Delta t_z=2b_{\rm tot}I.$$

The normal sees only $U(0)$ and $U_S(0)$ on a null background and has delay $I/T$. The BI tree part of each photon delay is the same. The extra delay of either photon for the equal-mass hyper is $2\alpha^2 I/(3m^4)$. It gives the same fractional coefficient as the pressure and weak-bias test. Divide by a separately prepared reference period to predict a phase in cycles. This is the small-probe limit of the [earlier exchange](../LAW-0134/exchange.md), with support work and reflection delays excluded. Pump recoil enters beyond the prescribed weak-probe limit. Derivative terms can matter at finite bandwidth. A null pump cannot see sextic terms because its invariants vanish. A non-null bias is required for the higher-order challenge.

## Exploratory combined prediction in a uniform field

[Direct differentiation](closure.py) applies the matched F⁸ hyper action on G at one-loop order to three co-located, same-length standing waves with matched ideal boundaries. For a dimensionless diagnostic choose $m_f=m_s=1$, $\alpha=1/100$, $\kappa m_f^4/e^2=1/100$. These are illustrative couplings. The geometry is uniform and the wavelengths must remain large compared with all microscopic lengths. Use the same fundamental harmonic in all fields, pre-arm a cycle comparator from the bias record, and stop at $N=2^{20}$ positive scalar turns. The target is $N(v_i/v_{\rm normal}-1)$ in unwrapped cycles to first order in the loop. Independently evaluate the y ratio from $(dp_x/d\rho)/(-p_x/\rho)$ and take its square root. The two calculations agree to better than $10^{-40}$ in the 60-digit arithmetic. This checks two routes through the same action, without new data.

| $eB/m_f^2$ | y relative to normal | z relative to normal | y minus z |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| .025 | −.173638 | −.173772 | .000134 |
| .05 | −.692149 | −.694279 | .002130 |
| .10 | −2.731626 | −2.764469 | .032844 |

At .05 a ±1/32-cycle allowance per channel would separate either photon from the uncorrected zero-slip hypothesis. It could not resolve the photon difference. A differential apparatus would need a total error below .001065 cycle to distinguish bands centered on zero and .002130. This distinction is why the scalar comparator matters. Use a 21-bit turn register, independent bias setting, phase retention and full accounting of losses. These error targets are design requirements. Higher-loop and higher-derivative uncertainties, possible separate scalar terms and finite preparation accuracy have not been shown to meet them. The table is a prediction of the stated truncated model. [Exact inputs and numerical outputs](closure.csv).
