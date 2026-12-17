# A shared cutoff does not select the gravitational coupling

**Result at unit cutoff.** One copy of the proposed inventory gives a flat, weak-background inverse fine-structure constant **155.66415**. The imported Newton prescription gives **0.02638** for the squared reduced Planck mass from its mobile particle, or **−0.02667** including one continuum vector. No positive integer count of identical charged matter inventories coupled to one photon fits the two reference numbers within 1%. An explicit curvature extension changes the Newton coefficient while leaving the entire flat transfer unchanged.

Internal audit of B's review of [#395](https://github.com/prabhatg/no-time-physics/pull/395), items 1–2. [Design](protocol.md) · [independent current check](mobile.py) · [inputs and solver](count.py) · [outputs](count.log). The targets 137 and 1 are B's illustrative calibration in cutoff units. No conversion to an observed mass spectrum or SI gravity has been established.

## Flat susceptibility

For m=.1 the [face determinant](../vacuum/README.md) gives
$$
 \beta_f=(\cosh(8\operatorname{asinh}(m/2))-1)^{-1}=12.3450686173.
$$
This is the coefficient of $\phi^2/2$. The Wilson determinant adds $\beta_D=.04229090343$ from the [parent calculation](../hessian.log). I checked it by a different reduction after seeing the parent formula. Write $M=m+\sum(1-\cos k_i)$, $Q=M^2+\sum\sin^2 k_i$, $S=(M-i\gamma\cdot\sin k)/Q$ and $V_x=\sin k_x+i\gamma_x\cos k_x$. The transverse momentum derivative of the current bubble, integrated by parts in the periodic y direction, gives
$$
 \beta_D=-\tfrac12\langle\operatorname{tr}[(\partial_y S)V_x]^2\rangle
 =\left\langle\frac{2-4a^2}{Q^2}\right\rangle,
 \quad a=\sin k_x\sin k_y\left[1-\frac{2(M+\cos k_x)(M+\cos k_y)}{Q}\right].
$$
Here the square is inside the spin trace. The diamagnetic term has no transverse momentum derivative. The reduction follows from $\partial_y S=-S V_y S$ and the Clifford trace. The 48-node ordinary product Gauss rule gives .042290903449, within 2×10⁻¹¹ of the recorded parent value. For rationalized charge convention the conditional $\alpha^{-1}=4\pi(\beta_f+\beta_D)$. The dominant term comes from the local faces. This is a Hessian about a prescribed trivial field. A measured Coulomb charge would also require the phase, pole and a long-distance force calibration.

## Newton comparison

Set $\ell=1$, $M_P^2=1/(8\pi G)$ and use the [same continuum cutoff dictionary](../../LAW-0173/induction.md) as the prior studies. The single light unit-charge Dirac field contributes $W_D=2(e^{-x}-x E_1(x))$ at $x=\log^2(1+m)/(4\pi)$. In these units $M_P^2=W/(24\pi)$. The face fields affect the electric determinant but are independent from square to square. There is no propagating four-dimensional scalar count for them. Their curvature coupling is unspecified and held zero in this table. Heavy lattice partners and the curvature dependence of the gauge integral are not derived. The two site and electric rows substitute the [Gaussian vector contact proxies](../vacuum/audit.log) at the first scale in place of the continuum vector. These use the face-only Maxwell saddle and are diagnostics of uncertainty.

| Hypothesis | W | Squared Planck mass | Formal G |
|---|---:|---:|---:|
| Mobile field alone | 1.98893 | .026379 | 1.50835 |
| Mobile plus continuum Maxwell | −2.01107 | −.026673 | −1.49174 |
| Mobile plus site-slice projection | 2.35778 | .031271 | 1.27238 |
| Mobile plus electric-slice projection | .11202 | .001486 | 26.78131 |

A negative sign fails the target. Before including the vector, 38 copies meet the gravitational target at 1%, but give inverse alpha 5915.24. With a single shared vector, 40 give 6226.57. In fact one copy already exceeds the electromagnetic band. Even adding only extra Wilson particles while holding one face inventory fixed cannot repair the overshoot at this order.

**Separate log-only thought experiment.** B's common log 51.5 would require $\sum q^2=137\cdot3\pi/103=12.536$ with only Dirac screening. The massless carrier-only target is $12\pi=37.699$ Dirac fields. At 38 unit charges one gets inverse alpha 415.29. A sum of squared charges of 12.5 with 38 fields can fit both arithmetic targets but is a different charge inventory. For instance twelve fields of charge one, two of charge one half and 24 neutral Dirac fields achieve that sum, requiring a suitable charge unit. This is not the tested compact model. B's log is also different from the actual cutoff-to-gap log of the m=.1 trial.

## Why a flat experiment and a wall do not fix the subtraction

Use a dimensionless weak curvature $R$ sampled per plaquette, with six plaquettes per four-cell. Replace the four-site face kernel by $e^{\xi R}K$. At fixed measure this shifts minus log Z by $24\xi R$ per cell on constant curvature, without affecting any flat field dependence or any normalized gauge observation at fixed metric. With the convention $-M_P^2 R/2$ the shift is **−48ξ**. For example ξ≈−.021389 would absorb the whole discrepancy in the negative-vector row. That is a free curvature term. Even a change acting on the physical spectrum, $m_f^2\mapsto m_f^2+\xi R$ at fixed Wilson mass, has a large undetermined slope. Differentiate the face log determinant to get $[4/(m\sqrt{4+m^2})]\sinh A/(\cosh A-\cos\phi)$, $A=8\operatorname{asinh}(m/2)$. The magnitude of the induced shift per unit ξ lies between 47.29 and 1214.94 by the two extreme cosines. A weakly curved lattice rule or a gravity-sensitive measurement must fix this extension.

A uniformly applied volume term shifts the [absolute free energy](../vacuum/README.md) in both regions equally. For an interface of area S advanced by dx the bulk action change is $(f_1-f_2)S\,dx$ with a signed orientation. A stationary wall can constrain that difference if its tension, curvature, external forces and any change of material composition are separately known. It cannot measure the common offset. A mass-dependent normalization instead changes the pressure difference and must be included when varying the material background. No wall dynamics or metric variation follows from the flat lattice. Local conserved energy exchange is a distinct question.

Run **bash replay.sh** with the parent and vacuum logs present. Seven Z3 exclusions and one arithmetic control check the specified inequalities and offsets. They do not verify continuum gravity or the polarization quadrature.
