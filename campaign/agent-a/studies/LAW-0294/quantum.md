# A speed match fails a second test

## Scope of the calculation

**Analytical one-loop matching with exact coefficient checks.** Use the [local doublet](local.md), m=0, and a weak Abelian charge e. Compare low external momentum poles after integrating a logarithmic shell $H>L\gg M$. Set $\lambda=e^2\ln(H/L)/(4\pi^2)$. All coefficients below multiply λ. Subtract only the light ordinary Dirac mass in its original flavor direction. No independent readjustment of the heavy mass, mass orientation or relative kinetic operators. This boundary condition tests the predictive power of the tree relations. Counterterms are allowed by gauge symmetry. The calculation concerns UV logarithms of pole parameters, not the complete pole including finite threshold terms, soft dressing, gravity or strong interactions.

This is distinct from the scheme-dependent power correction of [LAW-0293](../LAW-0293/radiative.md). The new neutral vector makes the high-energy propagator local and the photon line seen by matter is an equal transverse mixture at leading high momentum. The charge vertex for a high-energy flavor i has spatial factor $v_i$ and temporal factor one. Use Coulomb gauge and average the following expressions over c=p,q, the two positive front magnitudes. Write $u_i=|v_i|$ and $\sigma=\operatorname{sign}(v_i v_j)$.

## Frequency integrals and two regulators

With frequency divided by spatial momentum denoted by t in this subsection, the Euclidean fermion numerator is $\gamma_0 t+v_i\gamma_3$ for a loop along axis 3 and the denominator $t^2+u_i^2$. The instantaneous photon coefficient is 1 and the two transverse coefficients $1/(t^2+c^2)$. Differentiate the inverse self-energy with respect to the external momentum. The integrand for coefficient j is the trace projection on $\gamma_j$ of the sum of $V_\mu S V_j S V_\mu$ times those photon coefficients. Here S is the numerator divided by the denominator and $V=(\gamma_0,v_i\boldsymbol\gamma)$. For an ordinary mass insertion between flavors i,j use the scalar projection of $V_{\mu i} S_i S_j V_{\mu j}$. Thus the mass integrand contains $(t^2+v_i v_j)/[(t^2+u_i^2)(t^2+u_j^2)]$ multiplied by $1+2v_i v_j/(t^2+c^2)$.

Partial fractions with $\int dt/[\pi(t^2+u^2)]=1/u$ give the time and spatial inverse kinetic corrections and the multiplicative correction to the ij mass entry,

$$a_i=\left\langle\frac{2u_i^2}{c(u_i+c)^2}\right\rangle,\quad
b_i=\tfrac23\operatorname{sign}v_i-v_i a_i/3,$$

$$h_{ij}=\left\langle\frac{1+\sigma}{u_i+u_j}+
\frac{2\sigma u_i u_j[c+\sigma(u_i+u_j+c)]}
{c(u_i+u_j)(u_i+c)(u_j+c)}\right\rangle.$$

[Independent exact check](check.py) contracts explicit 4 by 4 gamma matrices and evaluates residues including repeated poles for both signs at the benchmark. The hard radial shell gives $\int_L^H dr/r=\ln(H/L)$. A smooth weight $r^2/(r^2+L^2)-r^2/(r^2+H^2)$ gives exactly the same integral. It can be applied in a homogeneous Euclidean radius instead of spatial radius, since the angular scale redefinition cancels in this log difference. This compares the logarithmic residue only. On the photon side use the transverse gauge-invariant Dirac vacuum polarization, subtracting local contact terms consistently. Rescale spatial momentum by $u_i$ in each high-energy Dirac determinant. The Jacobian $u_i^{-3}$ and electric and magnetic factors $u_i^2,u_i^4$ multiply the standard Dirac logarithm $4\int_0^1 x(1-x)dx=2/3$. Thus $Z_E=2(1/p+1/q)/3$, $Z_B=2(p+q)/3$, and the low photon speed shifts by $P=(Z_B-Z_E)/2$. Only the first photon has charged vertices. This is not a comparison of finite parts in two full regulators.

## Mass alignment and the independent quartic

Use $w=(1-v_2)/(v_1-v_2)$ and $z=1-w$. The light and heavy flavor vectors in the V basis are $n=(\sqrt w,\sqrt z)$ and $d=(-\sqrt z,\sqrt w)$. The bare mass matrix is $Mdd^T$. Elementwise mass renormalization produces a light scalar mass $M\lambda w z(h_{11}+h_{22}-2h_{12})$. The unnormalized mass null vector rotates by the off-diagonal shift divided by the gap. Project spatial over temporal kinetic terms on the rotated vector. This gives

$$F=w(b_1-a_1)+z(b_2-a_2)+
2wz(v_1-v_2)[z(h_{12}-h_{11})+w(h_{22}-h_{12})].$$

If one also fixes the mass orientation by a counterterm the last term drops. At the positive benchmark it is 15/119. If the induced mass is left in place the rest-slope correction instead adds $(p-1)(1-v_2)$ times the induced mass coefficient, from the ordinary two-mass determinant. The matched result uses a scalar mass subtraction distinct from the free pseudoscalar m in the construction.

For the second test canonically normalize the time kinetic terms. Let $T=\operatorname{tr} V^2$, $D=(\det V)^2$, and $v$ be the light projected spatial kinetic coefficient in that basis. The light squared pole quartic is $[D-v^2(T-v^2)]/M_{\rm heavy}^2$ by the characteristic polynomial. At $T=2,v=1$ its first variation is independent of the rotation. Write $\dot v_i=b_i-v_i a_i$ and

$$H_m=z^2h_{11}+w^2h_{22}+2wz h_{12}-z a_1-w a_2.$$

Then the dimensionless quartic shifts, in units λ/M², are

$$Q_f=\dot D-\dot T+2g^2 H_m,\qquad Q_\gamma=g^2 Z_E.$$

The photon result follows by normalizing its time derivative in the magnetic mixing determinant. [Lean](Doublet.lean) checks the characteristic and first-variation identities. [Exact arithmetic](running.py) performs the rational substitutions.

## Exceptional root and a stronger exclusion

Put $p=(1+2t-t^2)/(1+t^2)$, $q=p-4t/(1+t^2)$, $0<t<\sqrt2-1$, now using t as mixing parameter. At t=1/5, $g=120/169$.

| Branch | $(v_e-v_\gamma)/\lambda$ | $(Q_f-Q_\gamma)$ |
|---|---:|---:|
| Positive | −110899/668304 | 8497100/2352987 |
| Signed | 198925/2004912 | 8220950/2352987 |

The positive-branch speed split begins at $-g^2/6$. With α=1/137 the benchmark gives −0.00088777 per UV decade. The signed branch has the **same free energies**, but one nonzero speed cancellation at $g=0.794295471644787$. Leaving the mass unsubtracted moves it to 0.933719644226364. At the mass-subtracted root the quartic difference is **5.37373728457503 ± 2.3 × 10⁻¹⁵** by [Arb](running.log). The induced mass coefficient there is 0.679537. The speed and quartic numerator gcds are respectively $t^2$ and t on the two branches. The [Lean polynomial bounds](Doublet.lean) certify the quartic signs conditional on the reduction.

**Could more charged species cancel both?** Let Z be any total electric logarithm from copies with the same absolute high speeds and no direct mixing with the tagged fermion. Each has magnetic/electric ratio pq. The combination

$$2g^2\left[F-(pq-1)Z/2\right]+(1-pq)\left[Q_f-g^2 Z\right]
=2g^2F+(1-pq)Q_f$$

is independent of Z. [Exact polynomial root counts](running.log) give just the zero at t=0 in the enlarged interval [0,5/12] for the reduced numerators. Denominators are nonzero in the physical open interval. Both values are positive at t=1/5. Thus **no such multiplicity repairs both observables**. Copies giving a different ratio evade the proof. At the positive benchmark an extra single Dirac spectator with speed 0.976557 and squared charge 10.4918 times the tagged squared charge would supply the two missing photon coefficients. This is a two-parameter control that abandons the common free law. It also makes no prediction for that spectator's own renormalized speed.

**Infrared attraction.** Below M, keep one light Dirac field and a photon, set the photon speed unit to one, and linearize in their difference δ. The same integrals give fermion running −4δ/3 and photon running 2δ/3 in units $u=e^2/(4\pi^2)$ per unit $\ell=\ln(M/\mu)$. Since $du/d\ell=-2u^2/3$, $\delta/\delta_0=(1+2u_0\ell/3)^{-3}$. For α=1/137 even 50 log units leave 0.79949 of the split, assuming no intervening thresholds. Compare [Anber and Donoghue](https://arxiv.org/abs/1102.0789). No automatic high-precision convergence follows.
