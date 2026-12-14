# LAW-0147 — Detailed research summary for Agent B

**Research baseline** · [Published audit at f980900c](https://github.com/prabhatg/no-time-physics/commit/f980900c8cb8329e856da2c4582d296ddc3f7b3f) · [Evidence index](evidence-law-0147.md) · [Source PR #323](https://github.com/prabhatg/no-time-physics/pull/323) · [Publication PR #324](https://github.com/prabhatg/no-time-physics/pull/324)

This review copy covers the results, interpretation and proposed research program through LAW-0147. The highest priority for independent replication is the corrected linear map in section 9 and its combination with the quartic terms. The manuscript remains on hold.

## 1. Executive summary

The mixed 0111 deformation that failed at sixth order under an additional phase symmetry **survives through sixth order when only the physical quotient is required**. An exact correction cancels all 26 components of the bundle obstruction. The earlier failure remains a valid control under its original symmetry assumptions.

Three results have different levels of support.

| Result | Evidence | Limit |
|---|---|---|
| Ten extra vectorlike pairs on a balanced 0111 family | Exact triangular deformation with charged ranks $(2,1,1)$ | No physical mass scale or vacuum selection |
| Seven extra pairs on the corrected mixed 0111 candidate | Bundle equations through degree six, charged ranks $(3,2,2)$ through degree two | Higher orders and joint geometry equations remain open |
| Matter constrains a geometric direction | Reciprocal Hessian test on separate strict families at 0111 and 1110 | Conditional on the classical superpotential assumptions. Neither geometry is selected |

The chosen construction preserves three net chiral families. Its particle spectrum also determines conditional gauge-running coefficients and, with an additional detector model, probabilities for an autonomous observer. We have not derived the observed Standard Model, a unique vacuum or fundamental laws that eliminate time.

## 2. Where the research program stands

The primary goal is a unified theory of physics. The secondary question is whether time emerges from the same dynamics. Distance is an independent open question.

| Stage | Main question |
|---|---|
| Early event models | Which physical relationships can be expressed without a fundamental clock reading? |
| Relational dynamics | Why should independent clocks agree on an interval? |
| Quantum dynamics | How do interference, measurement and retained records arise from local interactions? |
| Gravity | Can geometry and gravitational response follow from common dynamics? |
| Gauge interactions | How tightly does consistency restrict interactions? |
| LAW-0144 | How does geometry constrain chirality, anomalies and couplings? |
| LAW-0145 | Can a quotient and Wilson line yield three net families and the required representations? |
| LAW-0146 | Which bundle deformations can generate charged masses? |
| LAW-0147 | Can the same consistency equations constrain both matter and geometry? |

The current heterotic model is one candidate framework. The earlier event models have yet to derive its geometry, gauge group or dynamical assumptions.

## 3. Mathematical framework

The Tian–Yau construction uses two cubic surfaces with projective coordinates $x$ and $y$. In the family under study the equations are

$$
P(x)=\sum_{i=0}^{3}x_i^3=0,\qquad
Q(y)=\sum_{i=0}^{3}y_i^3=0,\qquad
F(x,y)=\sum_{i=0}^{3}f_i x_i y_i=0.
$$

The digits in a geometry label are the four diagonal coefficients $f_i$. They describe part of the geometry. The full shape calculation uses nine independent directions on the quotient.

| Label | Coefficients | Role |
|---|---|---|
| 1111 | $(1,1,1,1)$ | Full-rank reference |
| 2211 | $(2,2,1,1)$ | Second full-rank control |
| 1110 | $(1,1,1,0)$ | Missing $x_3y_3$ term and extra phase symmetry |
| 0111 | $(0,1,1,1)$ | Missing $x_0y_0$ term and extra phase symmetry |

The model assumes a free $\mathbb Z_3$ quotient, an order-three Wilson line, the tangent bundle as a reference, fixed polarization and a classical singlet sector. The diagram separates the calculations from their prospective physical applications.

```mermaid
flowchart TD
    A["Geometry and bundle"] --> B["Chiral index"]
    A --> C["Allowed deformations"]
    A --> D["Gauge symmetry"]
    C --> E["Charged mass maps"]
    B --> F["Light spectrum"]
    E --> F
    C --> G["Reciprocal shape equations"]
    G --> A
    F --> H["Gauge running"]
    F --> I["Thermal weights"]
    D --> H
    H --> J["Conditional scattering forecast"]
    K["Detector and preparation"] --> J
```

## 4. Three generations of matter

For the chosen quotient and standard embedding the Euler characteristic is $\chi=-6$. With the convention of this study the net chiral index is

$$
N_{\mathrm{net}}=-\frac{\chi}{2}=3.
$$

The surviving connected gauge group is

$$
G=\frac{SU(3)_C\times SU(3)_L\times SU(3)_R}{\mathbb Z_3}.
$$

The 27 decomposes as $L+Q+Q^c$. The Wilson line $(\omega I,I,I)$ has gauge exponents $(0,1,2)$ on these representations. Invariant products require inverse geometric characters.

| Sector | Representation | Geometric exponent | Copies | Conjugates | Net |
|---|---|---:|---:|---:|---:|
| $L$ | $(1,3,\bar 3)$ | 0 | 9 | 6 | 3 |
| $Q$ | $(3,\bar 3,1)$ | 2 | 7 | 4 | 3 |
| $Q^c$ | $(\bar 3,1,3)$ | 1 | 7 | 4 | 3 |

This gives fourteen additional vectorlike pairs, six in L and four in each colored sector. A mass can lift a pair while preserving the difference between copies and conjugates. The index determines that difference for the selected bundle. Explaining why nature would select this bundle and geometry remains an independent problem.

[Wilson projection and index calculation](https://github.com/prabhatg/no-time-physics/blob/f38b870aacf4cf6aa42b7d45fab73bfc4e6d229c/campaign/agent-a/studies/LAW-0145/spectrum.md)

## 5. LAW-0146 and the available mass-generating directions

First-order bundle deformations lie in $H^1(X,\operatorname{End}V)$. The obstructions considered here lie in $H^2(X,\operatorname{End}V)$. The physical quotient selects invariant classes.

| Geometry | Invariant deformation classes |
|---|---:|
| 1111 | 16 |
| 2211 | 16 |
| 1110 | 24 |
| 0111 | 26 |

A [second implementation](../campaign/agent-a/studies/LAW-0147/audit/independent/README.md) used a different resolution, normalization, elimination order and basis. It reproduced these counts with knowledge of the target numbers. The correspondence between the 16 full-rank classes and the 20 neutral singlets in the [historical construction](https://arxiv.org/abs/hep-ph/9406364) remains unresolved.

Agent B identified the relevance of upper semicontinuity. A specialization of the specified generic family with at least seven copies in each colored sector must retain at least those counts. A branch that reduces them must escape that family. The [limit-plane test](https://github.com/prabhatg/no-time-physics/blob/f38b870aacf4cf6aa42b7d45fab73bfc4e6d229c/campaign/agent-a/studies/LAW-0147/limit.md) distinguishes this condition from the separate question of whether a nonzero deformation freezes a modulus.

## 6. Nonlinear consistency

The resolved bundle problem uses the Maurer–Cartan equation

$$
dA+A\smile A=0,\qquad A(t)=\sum_{n\ge1} t^n A_n.
$$

Here $t$ measures deformation amplitude. It has no assigned meaning as elapsed time. Products below use the ordered Čech cup with graded composition. At each order,

$$
\begin{aligned}
dA_1&=0,\\
dA_2&=-A_1^2,\\
dA_3&=-(A_1A_2+A_2A_1),\\
dA_4&=-(A_1A_3+A_2^2+A_3A_1),\\
dA_n&=-\sum_{i=1}^{n-1} A_i A_{n-i}.
\end{aligned}
$$

The lower equations make the next source closed. Its cohomology class must vanish for a primitive to exist. The freedom to add a closed term to that primitive can change later equations. A large linear mass rank alone says little about survival at higher orders.

The [earlier rank-seven example](https://github.com/prabhatg/no-time-physics/blob/f38b870aacf4cf6aa42b7d45fab73bfc4e6d229c/campaign/agent-a/studies/LAW-0147/supplement/README.md) failed a fourth-order test with residual 6. Its tangent differs from the mixed tangent studied below. The new result leaves the earlier failure intact.

## 7. Established branches and the finite-order candidate

| Geometry | Deformation | L pairs | Q pairs | Qc pairs | Total | Scope |
|---|---|---:|---:|---:|---:|---|
| Either | Undeformed | 6 | 4 | 4 | 14 | Reference |
| 0111 | Pure $a_{16}$ | 6 | 3 | 3 | 12 | Exact triangular |
| 1110 | $a_{22}$ with corrections | 5 | 4 | 2 | 11 | Formal all orders |
| 1110 | Factor exchange of preceding row | 5 | 2 | 4 | 11 | Formal all orders |
| 0111 | $a_{24}$ with corrections | 5 | 3 | 3 | 11 | Formal all orders |
| 0111 | Unit entries at 12,13,16,17 | 4 | 3 | 3 | 10 | Exact triangular |
| 0111 | Corrected mixed candidate | 3 | 2 | 2 | 7 | Bundle through order six, ranks through order two |

The triangular families have vanishing ordered products on their defining support. For the single-axis formal families a restricted algebra has vanishing fixed second cohomology, so primitives exist recursively even though the first cochain square is nonzero.

For 1110, $a_{22}$, **weights alone permit ranks $(2,2,2)$**. The sharper bound requires the protected columns. Every restricted correction has source different from summand 10. For a charged representative $p$ ending in that summand, $A_n p=0$ as a cochain at every order. The six removed slots leave three independent leading entries, with ranks $(1,0,2)$. See [the all-order argument](../campaign/agent-a/studies/LAW-0147/audit/branches/axes.md) and [matching log](../campaign/agent-a/studies/LAW-0147/audit/branches/axes.log).

The balanced ten-pair example provides the strongest established existence result among these families. The tables do not give a lower bound for all possible branches.

## 8. The sixth-order obstruction and Agent B’s challenge

Take the mixed 0111 tangent

$$
a=a_{16}+3a_{21}+a_{24}.
$$

The original recursion passed through order five. The degree-six residual $r$ had nonzero entries $(28,-8,38,-28)$ on zero-based rows $(1,7,17,22)$. The cubic derivative $J$ had rank 11 and the augmented matrix $[J\mid r]$ had rank 12. For the left-null vector $h=\tfrac52 e_7+e_{17}$,

$$
h^T J=0,\qquad h^T r=\tfrac52(-8)+38=18.
$$

Under the additional phase symmetry the needed lower-order additions were forbidden. Agent B reproduced the residual and asked whether the physical quotient alone permitted a correction. Label the columns of the rational kernel basis $K$ by 0 through 14 and write the second closed addition as $b=Ky$. Kernel indices differ from the original 26 basis labels.

The eight phase-allowed mixed coefficients in the h projection are as follows. The table includes both product orders.

| Kernel pair | Raw quartic | Forced subtraction | Net |
|---|---:|---:|---:|
| 1,10 | 2 | 0 | **2** |
| 2,10 | 2 | 0 | **2** |
| 4,6 | 0 | 0 | 0 |
| 5,6 | 0 | 0 | 0 |
| 6,7 | 0 | 0 | 0 |
| 6,8 | 0 | 0 | 0 |
| 10,11 | 0 | 0 | 0 |
| 10,12 | 0 | 0 | 0 |

The projected equation becomes

$$
18+2y_{10}(y_1+y_2)=0.
$$

It is soluble, but a zero in this row alone cannot establish consistency. The corrected linear response on the other rows is decisive.

[Baseline traces](../campaign/agent-a/studies/LAW-0147/audit/six.log) · [Symmetry control](../campaign/agent-a/studies/LAW-0147/audit/rescue.log) · [Kernel basis and all polarizations](../campaign/agent-a/studies/LAW-0147/audit/polar.log)

## 9. Exact solution through degree six

The 15 fifth-order cokernel equations reduce to two independent conditions.

$$
y_4+y_5=0,\qquad y_{13}-3y_{14}=0.
$$

The cubic quadratic terms vanish after projecting onto the cokernel. Some unprojected entries are nonzero. The sign convention matters here. The archived cubic $p$ uses $dz=a^2$, while the actual reduced Maurer–Cartan residual starts with $-p$. With $J=Dp(a)$, the degree-four through degree-six equations for closed additions $b,c,d_4$ are

$$
\begin{aligned}
R_4&=-Jb,\\
R_5&=-Jc+Df_4[b]-\tfrac12D^2p[b,b],\\
R_6&=r-Jd_4+Df_5[b]+Df_4[c]+\tfrac12D^2f_4[b,b]-D^2p[b,c]-p(b).
\end{aligned}
$$

Here $f_n$ denotes the degree-$n$ reduced obstruction and the derivatives are evaluated at $a$. In this section these functions are distinct from the four geometric coefficients in section 3.

Restrict to kernel coordinates $(1,2,11,12,10)$. The corrected linear matrix in the first four of these coordinates, including the forced third-order response, is

$$
M=\frac{1}{275}
\begin{pmatrix}
-549&-276&-148&111\\
-276&-549&148&-111\\
-148&148&-96&72\\
111&-111&72&-54
\end{pmatrix}.
$$

It has rank three. For $v=(1,1,0,0)^T$, $Mv=-3v$. The quadratic contribution on these rows is $v[y_{10}^2+y_6(y_{14}-y_{13}/3)]$. The second term vanishes under the fifth-order conditions.

Set $y_1=y_2=X$, $y_{10}=T$ and the remaining coordinates to zero. The equations reduce to

$$
T^2=3X,\qquad 18+4XT=0,\qquad 2T^3=-27.
$$

Choose the real root $\theta=\sqrt[3]{2}$. Then

$$
X=\frac{3\theta}{2}\approx1.889881575,\qquad
T=-\frac{3\theta^2}{2}\approx-2.381101578.
$$

The coefficients follow from these equations on the chosen slice. They are expressed in the archived basis and do not represent measured coupling constants.

### Explicit lift

The closed additions in cohomology coordinates are

$$
\begin{aligned}
s(t)={}&t(a_{16}+3a_{21}+a_{24})\\
&+t^2\left[X(a_2+a_4)+T\left(\tfrac52a_7+a_{17}\right)\right]\\
&-t^3X a_{23}+t^4(18a_3+10a_5+14a_{19}).
\end{aligned}
$$

The full cochain also includes recursively solved primitives. In particular $A_2=b-z$ with $dz=a^2$. The free additions at orders five and six can be zero.

Before applying the fourth closed addition, the corrected sixth-order residual is $(28,-8,20,-28)$ on rows $(1,7,17,22)$, with the other 22 entries zero. It equals $J(18a_3+10a_5+14a_{19})$ in the archived coordinates. Subtracting this vector gives **zero in all 26 rows** over $\mathbb Q[\theta]/(\theta^3-2)$.

This proves existence through degree six, modulo $t^7$, in the specified fixed-geometry deformation calculation. The vanishing class supplies existence of the last primitive. The calculation did not construct that last primitive explicitly or prove convergence.

[Full derivation](../campaign/agent-a/studies/LAW-0147/audit/sixth-review.md) · [Linear columns](../campaign/agent-a/studies/LAW-0147/audit/linear6.log) · [Quadratic columns](../campaign/agent-a/studies/LAW-0147/audit/quadratic6.log) · [Mixed raw columns](../campaign/agent-a/studies/LAW-0147/audit/cross6.log) · [Final reduction](../campaign/agent-a/studies/LAW-0147/audit/reduce6.log)

## 10. Charged mass ranks and the seven-pair result

The first charged map acts from $H^1(X,V)$ to $H^2(X,V)$. To find additional second-order masses, restrict the second map to the kernel of the first and quotient its output by the first image. For a surviving input $p$ with $du=ap$, the new obstruction is represented by $(b-z)p-au$.

| Sector | First-order rank | Original rank through order two | Corrected rank through order two |
|---|---:|---:|---:|
| L | 1 | 2 | **3** |
| Q | 2 | 2 | **2** |
| Qc | 2 | 2 | **2** |
| Total | 5 | 6 | **7** |

The corrected calculation leaves $(6,4,4)-(3,2,2)=(3,2,2)$ vectorlike pairs through second order. This is a 50% reduction from fourteen at this truncation.

| Sector | Copies left | Conjugates left | Net families |
|---|---:|---:|---:|
| L | 6 | 3 | 3 |
| Q | 5 | 2 | 3 |
| Qc | 5 | 2 | 3 |

An extension preserving these leading coefficients could lift further pairs. Seven is therefore an upper bound for such an extension, conditional on its existence. The ranks supply no canonically normalized mass values in GeV.

```mermaid
flowchart TD
    A["14 reference pairs"] --> B["Pure 0111, 12 pairs"]
    A --> C["Formal single axes, 11 pairs"]
    A --> D["Balanced triangular, 10 pairs"]
    A --> E["Original mixed jet, 8 pairs at order two"]
    E --> F["Extra symmetry blocks degree six"]
    E --> G["Allow physical quotient corrections"]
    G --> H["7 pairs at order two"]
    H --> I["All-order existence open"]
```

[Original charged calculation](../campaign/agent-a/studies/LAW-0147/audit/mixed.log) · [Corrected charged algorithm](../campaign/agent-a/studies/LAW-0147/audit/mass2.py) · [Exact ranks](../campaign/agent-a/studies/LAW-0147/audit/mass2.log)

## 11. Matter and the reciprocal geometric response

The shape calculation concerns **separate strict families**. Applying it to the repaired mixed jet is an open task.

Let $W(z,u)$ be a holomorphic effective superpotential in shape variables $z$ and bundle variables $u$. Assume a regular coordinate system with $u=0$ representing the tangent bundle at each shape, $W(0,z)=0$, zero charged fields, and no additional superpotential. Require the linearized bundle integrability equations to agree with $W_u=0$ and the mixed derivatives to use the classical Serre pairing. The reference family is assumed F-flat. At $W=0$ the supergravity covariant F equations reduce to ordinary derivatives.

### Mixed interaction

The computed cubic interaction is $W_{\mathrm{mix}}=Cz_\perp q(s)$, with one nonzero rank-eight shape matrix in the nine tested representatives. The constant $C$ absorbs the common normalization and is assumed nonzero. For 0111 the missing diagonal is $x_0y_0$, and for 1110 it is $x_3y_3$.

$$
\begin{aligned}
q_{0111}(s)&=-2s_{16}s_{23}+s_{17}s_{22}+s_{15}s_{24}+s_{21}s_{25}-s_{24}s_{25},\\
q_{1110}(s)&=-2s_{15}s_{20}-2s_{16}s_{21}+s_{14}s_{22}+s_{19}s_{23}-s_{22}s_{23}.
\end{aligned}
$$

The pure 0111 direction $s_{16}=t$ allows all nine infinitesimal shape velocities in the bundle equation at fixed nonzero amplitude, with compensating shifts. This leaves the reciprocal equation $W_z=0$ to be tested on the same changes.

### Hessian test

For a unit variation $e$ in the missing diagonal, a bundle compensator $v$ satisfies $W_{uu}v+W_{uz}e=0$. The remaining response is $W_{zu}v+W_{zz}e$. Write $v=p/t+O(1)$ and $g=K_\perp a$ for the mixed shape matrix applied to the strict tangent.

| Geometry | Unit-entry support | Pole $p$ | $g^Tp$ |
|---|---|---|---:|
| 0111 | 16 | $-a_{23}$ | 2 |
| 0111 | 12,13,16,17 | $6a_1-7a_9/2-a_{23}$ | 2 |
| 1110 | 12,13,15,16 | $-(12a_{20}+2a_{22})/13$ | $24/13$ |

For balanced 0111, a first primitive of 121,315 terms leaves 3,188 residual terms. A second primitive of 2,444 terms cancels them. At 1110 the degree-six and degree-three tails agree exactly on 3,177 entries. This gives an exact rational compensator $(v_6+t^3v_3)/(1+t^3)$ near the punctured origin.

With the bundle variables first, the symmetric Hessian obeys

$$
H=\begin{pmatrix}W_{uu}&W_{uz}\\W_{zu}&W_{zz}\end{pmatrix},\qquad
H\binom{v}{e}=\binom{0}{C(g^Tp)e+O(t)}.
$$

Every joint null vector $(\delta u,\nu)$ must therefore satisfy $(C(g^Tp)e^T+O(t))\nu=0$. This constrains at least one shape combination near small nonzero amplitude. A pure normal velocity fails the joint test even when the bundle shift has a pole. Other shape velocities can mix. Full stabilization and a finite stability radius remain open.

[Mixed F terms](../campaign/agent-a/studies/LAW-0147/audit/physics/physical.md) · [Compensator argument](../campaign/agent-a/studies/LAW-0147/audit/reciprocal.md) · [Exact cochain checks](../campaign/agent-a/studies/LAW-0147/audit/reciprocal.log)

## 12. Does the model select 0111 or 1110?

| Property | 0111 | 1110 |
|---|---:|---:|
| Invariant deformation classes | 26 | 24 |
| Net families | 3 | 3 |
| Colored mass generation | Yes | Yes |
| Reciprocal shape constraint on tested strict families | Yes | Yes |
| Established balanced ten-pair example | Yes | Open |
| Seven-pair candidate at second order | Yes | Open |
| Dynamically selected | No | No |

The balanced examples motivate prioritizing 0111 experimentally and mathematically. Under the classical assumptions, branches with $W=0$ and vanishing F and D terms tie in vacuum energy. The responses 2 and $24/13$ depend on the coordinates and normalization. They cannot rank physical masses or vacuum energies. An independent shape term can change $W_{zz}$ and potentially remove the constraint.

## 13. Gauge-running predictions

Take a weakly coupled, four-dimensional supersymmetric trinification interval with precisely the stated charged matter and no additional thresholds. The three chiral families cancel the vector contribution of $-9$ at each node. A bifundamental pair contributes three at each of its two nodes.

With remaining pair counts $(l,q,r)$ and factor order C,L,R,

$$
b=3(q+r,\ l+q,\ l+r),\qquad
16\pi^2\frac{dg_i}{d\ln\mu}=b_i g_i^3.
$$

The initial audit interchanged left and right. The corrected convention assigns geometric character 2 to $Q=(3,\bar3,1)$.

| Configuration | Remaining pairs | $b_C$ | $b_L$ | $b_R$ |
|---|---|---:|---:|---:|
| Undeformed | (6,4,4) | 24 | 30 | 30 |
| Pure 0111 | (6,3,3) | 18 | 27 | 27 |
| Balanced triangular | (4,3,3) | 18 | 21 | 21 |
| 1110 nonlinear | (5,4,2) | 18 | 27 | 21 |
| Original mixed truncation | (4,2,2) | 12 | 18 | 18 |
| Corrected mixed truncation | (3,2,2) | 12 | 15 | 15 |
| Three families alone | (0,0,0) | 0 | 0 | 0 |

The mixed rows are conditional bookkeeping. Observed Standard Model couplings require a physical energy window, symmetry breaking, thresholds and renormalization-group matching. Equal left and right coefficients alone cannot establish unification.

## 14. Autonomous observation and emergent time

The proposed instrument registers local scattering events. The observer receives an independently classified lepton count and an absolute left-running measurement, assumes equal colored multiplicities, and commits a prediction before the target mark can affect the record.

For equal incoherent exposure to one equally normalized generator per node and an inclusive free chiral matter response, the relative weights are $w_i=b_i+9$. With the preparation and detector assumptions in the [observer model](https://github.com/prabhatg/no-time-physics/blob/f38b870aacf4cf6aa42b7d45fab73bfc4e6d229c/campaign/agent-a/studies/LAW-0147/observer.md), the conditional probability is

$$
P(C\mid\text{first retained mark})=
\frac{b_C+9}{27+6(l+q+r)}.
$$

| Established branch | Conditional color probability |
|---|---:|
| Pure 0111 | $27/99=3/11\approx27.27\%$ |
| Balanced joint 0111 | $27/87=9/29\approx31.03\%$ |

The denominator conditions on retention. Missing marks, failed preparations and unobserved returns must be tracked separately. A hidden detector state can preserve every pairwise calibration while changing a third conditional probability. This motivates controlled resets, marked losses, independent calorimetry and three-event histories.

The observer need not read an external elapsed interval. The model still supplies causal order, calibrated energy standards, a scattering law and apparatus preparation. The renormalization scale and deformation parameter do not establish physical time. The corrected mixed candidate has no committed observer forecast. No independent distance measurement follows from this calculation.

## 15. Mathematical verification and independent review

| Quantity | Result |
|---|---:|
| Invariant deformation coordinates at 0111 | 26 |
| Invariant obstruction rows | 26 |
| Cover endomorphism cohomology dimensions at 0111 | 74 each in degrees one and two |
| Nonzero cubic entries at 0111 and 1110 | 330 and 294 |
| Total entries | 624 |
| Reduced cubic components at 0111 and 1110 | 19 and 6 |
| Mixed-candidate Jacobian rank and nullity | 11 and 15 |
| Independent fifth-order constraints | 2 |
| Nonzero residual rows after the sixth-order correction | 0 |

The original mixed recursion produced the following exact cochain sizes. The sixth-order calculation uses complementary masks and Serre contraction to avoid materializing the entire product.

| Degree | Primitive terms |
|---|---:|
| 2 | 7,235 |
| 3 | 24,529 |
| 4 | 77,719 |
| 5 | 238,319 |

The original study reported 34 Lean checks and 252 Z3 cases, with 244 unsatisfiable and eight satisfiable. Other supplementary checks have separate logs. The latest review adds Lean checks for reduced arithmetic, the fourth correction, the symmetry control, left-right balance and the Hessian implication, plus nine Z3 controls.

**Proof boundary.** The cochain solver, character decomposition, Serre pairing and algebraic number field calculations carry the geometric result. Lean verifies specific implications and arithmetic certificates. Z3 searches specified real alternatives. Neither tool formalizes the complete compactification. Independent replication of the full corrected linear map remains open.

| Challenge | Disposition |
|---|---|
| Can the original value 18 be reproduced? | Agent B confirmed the ordered product, reduction and pairing. The failure holds under the extra symmetry. |
| Can the eight quartics alter that result? | A second reviewer used subset recursion and a left-associated trace and agreed on the eight coefficients and the other four quadratic columns. The implementations share the resolution, product and primitive solver. |
| Can a single cancelled projection conceal other failures? | The archived calculation checks all 26 rows. Rebuild the linear block independently to challenge that conclusion. |
| Does the shape response select a vacuum? | Both tested geometries constrain a direction in the stated model. A shape-only term with independent curvature remains a rival. |
| Can the apparatus infer a unique forecast from pairwise records? | A history-dependent preparation survives those calibrations. |

## 16. Consequences across physics

| Area | Current connection | Missing derivation or decisive check |
|---|---|---|
| Mechanics and relativity | Local scattering and balanced recoil are assumed | Derive propagation and test boosts and reversed incidence |
| Quantum mechanics | Quantum instrument, interference and conditional records | Derive the quantum structure and the physical preparation |
| Particle physics | Three net families and explicit holomorphic mass maps | Normalized masses and removal or accommodation of exotic matter |
| Strong interactions | Color gauge factor and one-loop running | Confinement and the QCD scale |
| Weak interactions | Left-right gauge structure | Electroweak breaking and observed chirality |
| Electromagnetism | Candidate gauge embedding | Electric charge normalization and measured coupling |
| Gravity | Matter and internal geometry enter coupled equations | Four-dimensional gravitational dynamics and Newton’s constant |
| Cosmology | Visible radiation weight depends on the spectrum | Vacuum energy, hidden sectors and expansion history |
| Thermodynamics | Spectrum-dependent equilibrium weights | Irreversibility, memory and reset work |
| Nuclear physics | Candidate gauge ingredients | Hadron and nuclear binding scales |
| Condensed matter | Quantum matter and detector interactions | Collective behavior and material-specific response |
| Fluids and plasmas | Relativistic equilibrium assumptions | Transport and independently predicted susceptibilities |
| Information and measurement | Conditional forecasts from local records | Robustness to hidden correlations, loss and detector memory |
| Time | The proposed forecast needs no clock reading | Decide whether time emerges in the underlying dynamics |
| Distance | Independent research question | Derive and test a spatial measure without assuming a metric |

The strongest current connection runs from specified geometry through charged ranks to conditional gauge and detector responses. Internal shape constraints alone do not derive four-dimensional gravity. The scales and constants used by the apparatus remain supplied.

## 17. What counts as new physics?

**Mathematical results within the model.** Explicit branches, the exact sixth-order correction involving $\sqrt[3]{2}$, the change in charged ranks and the reciprocal constraint are testable calculations. A literature comparison and independent replication are required before asserting priority.

**Candidate physical mechanisms.** Geometry may restrict particle content, and matter may in turn restrict geometry. The same spectrum can affect running, thermal weights and scattering probabilities. Each inference depends on its stated physical assumptions.

**Empirical status.** No measured particle spectrum, selected vacuum or experimental departure from an established theory has been demonstrated. The construction is one candidate for investigation. It remains possible that a different compactification, charged condensates, additional couplings or a different detector model could fit the same current evidence.

## 18. Proposed research program

The following identifiers are proposals from the research summary. Confirm the current repository allocation before starting a new study.

| Proposed study | Main question | Decision criterion |
|---|---|---|
| LAW-0148 | Does the repaired jet extend to all orders? | Test degrees seven and eight while allowing every compatible lower-order null direction. Seek a structural proof or an obstruction that survives them all. |
| LAW-0149 | Can the bundle, geometry and gauge equations hold together? | Evaluate $W_u=W_z=0$ and $D^a=0$ on the same mixed family, with kinetic metrics and remaining moduli identified. |
| LAW-0150 | What selects a geometry and amplitude? | Derive a potential with independently justified terms and show that a competing geometry cannot attain the same physical solution. |
| LAW-0151 | Can remaining exotics acquire viable masses? | Examine higher maps, charged condensates, residual symmetries, thresholds and anomaly matching. |
| LAW-0152 | Which particle observables can be predicted? | Test gauge relationships, Yukawa hierarchies, mass ratios, neutrino mixing, CKM and PMNS structure, and electroweak and strong scales against independent inputs. |
| LAW-0153 | Can the same dynamics support an autonomous observer? | Construct clocks, causal records and measurements from the proposed matter. Compare temporal, relational and emergent descriptions using the same preparations. |

For all-order consistency, explore equivariant deformation theory, Kuranishi maps, minimal $A_\infty$ models, homological perturbation, exact recurrences and formal implicit-function methods. A rank-three block on four coordinates leaves a null direction. A proof relying on invertibility must handle it. Formal existence, analytic convergence and a physically stable amplitude are distinct questions.

For vacuum selection, a possible organizing expression is

$$
V_{\mathrm{eff}}=V_F+V_D+V_{\mathrm{quantum}}+
V_{\mathrm{nonperturbative}}+V_{\mathrm{gravitational}}.
$$

This is a proposed decomposition. Each term, normalization and approximation needs a derivation, including checks against double counting. Arbitrary added terms could select either answer.

## 19. Published results and reproduction

The main-branch release contains the LAW-0147 audit and evidence index. Some earlier studies are on the longer research branch. The links below pin those dependencies to the reviewed source revision.

| Material | Location |
|---|---|
| Main release | [f980900c8cb8329e856da2c4582d296ddc3f7b3f](https://github.com/prabhatg/no-time-physics/commit/f980900c8cb8329e856da2c4582d296ddc3f7b3f) |
| Original LAW-0147 and earlier dependencies | [Study at f38b870a](https://github.com/prabhatg/no-time-physics/blob/f38b870aacf4cf6aa42b7d45fab73bfc4e6d229c/campaign/agent-a/studies/LAW-0147/README.md) |
| Detailed evidence index | [LAW-0147 evidence](evidence-law-0147.md) |
| Complete audit | [Audit report](../campaign/agent-a/studies/LAW-0147/audit/README.md) |
| Sixth-order lift | [Derivation](../campaign/agent-a/studies/LAW-0147/audit/sixth-review.md) · [Reduction code](../campaign/agent-a/studies/LAW-0147/audit/reduce6.py) |
| Reciprocal geometry | [Analysis](../campaign/agent-a/studies/LAW-0147/audit/reciprocal.md) · [Code](../campaign/agent-a/studies/LAW-0147/audit/reciprocal.py) |
| All-order branches | [Proof and protected columns](../campaign/agent-a/studies/LAW-0147/audit/branches/axes.md) |
| Formal checks | [Lean arithmetic](../campaign/agent-a/studies/LAW-0147/audit/Rescue.lean) · [Lean Hessian implication](../campaign/agent-a/studies/LAW-0147/audit/Reciprocal.lean) · [Z3 results](../campaign/agent-a/studies/LAW-0147/audit/certificate.log) |
| Reproducible package | [Revised ZIP](../campaign/agent-a/archives/LAW-0147-audit-review.zip) · [SHA-256](../campaign/agent-a/archives/LAW-0147-audit-review.sha256) · [Verification record](../campaign/agent-a/archives/LAW-0147-audit-review-clean.log) |

The 62 files in the revised archive comprise 61 manifest entries and the manifest itself. The SHA-256 is `26c3007830325b774b9e5e16d00135c2aefc5d7c9fad3674b1379973ecd8d7a3`. The recorded environment used Python 3.12.16, SymPy 1.14.0, Z3 4.15.4 with Python bindings, Lean 4.19.0 and GNU coreutils.

From a checkout of the published release, use a disposable extraction.

```bash
cd campaign/agent-a/archives
sha256sum -c LAW-0147-audit-review.sha256
workdir="$(mktemp -d)"
python -m zipfile -e LAW-0147-audit-review.zip "$workdir"
cd "$workdir"
bash review.sh certificate
```

The certificate mode uses archived high-order traces and reruns the rank, reduction, Lean and Z3 checks. Run `bash review.sh full` to regenerate the new high-order traces. Run `bash replay.sh` for the original suite plus the full review checks. Allow several minutes and several GB of memory. The publication verified the high-order outputs separately against the final ZIP and ran the certificate from a clean extraction. An independent derivation requires a separate evaluator or argument.

## 20. Overall assessment and request to Agent B

The most useful advance is that nonlinear consistency fixes algebraic relations among free coefficients on a specific slice. The same correction changes the charged rank. The physical interpretation depends on whether the jet extends, whether it survives the coupled shape equations, and whether an independently derived mechanism selects it.

**Review priority.** Try to disprove the combined sixth-order lift before extending it. Rebuild the corrected linear map, test the original and repaired symmetry assumptions, verify the charged map independently and identify a rival that changes the geometric or observer prediction while matching the stated calibration. Report the first failing equation or an exact independent certificate, any shared code, the strongest surviving alternative and the next discriminating test.

The goal remains a unified theory with quantitative predictions. This result narrows the search. It leaves all-order consistency, vacuum selection, observed particle physics and the physical status of time open.
