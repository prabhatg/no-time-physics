# Which scalar is a propagation mode?

Use the normalization of [LAW-0138](../LAW-0138/matching.md), signature $(-+++)$, $\hbar=c_{\rm light}=1$. Write $S=-F^2/4$, $P=-F\star F/4$, $T_{\mu\nu}=F_{\mu a}F_\nu{}^a+g_{\mu\nu}S$. The relevant flat-space local action at four derivatives contains

$$S-\tfrac12\sum_i(\partial q_i)^2+A(S^2+P^2)+B_{ij}T^{ab}\partial_a q_i\partial_b q_j+\cdots .$$

Use $f$ for the real canonical vacuum displacement and $p(u)$ for the pump field. Bars multiply A or B by $16\pi^2 f^4$. In the D4 example DD denotes motion transverse to the 7-branes, specifically the radial vector-multiplet scalar. ND is a real component of motion parallel to them. The two labels refer to string boundary conditions. Take fixed coupling, no bare masses, unbroken supersymmetry, zero temperature and a vacuum on the one-probe ray. Match the analytic massive contribution below all charged thresholds. The theory on the stack can remain gapless. A pole, a light cut or a nonlocal retarded response cannot simply be counted as a contact.

## The scalar observable

Take $u=t-z,v=t+z$, $F_{ux}=p$ in a local transverse orthonormal basis. Then $T_{uu}=p^2$ and $S=P=0$. In the Rosen frame of [the earlier wave solution](../LAW-0138/wave.md), rescale by the common beam radius $J$ before a focus. Up to a total derivative the scalar density becomes

$$\psi_u^T\psi_v+2p^2\psi_v^TB\psi_v,\qquad \psi=Jq.$$

At fixed positive counterfrequency with carrier $e^{-i\omega v}$ this gives $\psi'=2i\omega p^2B\psi$ for the envelope. The time-independent matrix here means a constant local coefficient in a parallel field basis. Path-dependent generators that fail to commute require ordering. With $I=\int p^2du$ and $\xi=2\omega I/(16\pi^2 f^4)$, the unwrapped DD minus scalar eigenphase is

$$\Phi_{D i}=\xi(\bar B_D-\bar B_i).$$

The zero pump or a co-propagating gradient gives zero. Reversing the electric sign leaves the slope invariant. Frequency and fluence are inputs. A relative phase would require coherent preparation and comparison of different fields, including a reference for their internal directions. The prediction is an amplitude or small-fluence derivative. No transducer, autonomy result or precision measurement is presumed.

**What cancels.** Universal localized heavy tensor exchange shifts $(A,B_i)$ by $(2k,k)$. In canonical four-dimensional Einstein variables with minimal two-derivative terms, reducing $b_R\,{\rm Ric}^2+c\,{\rm Ric}:T+\sum_i\eta_i\,{\rm Ric}:Y_i$ with $Y_i=dq_i\,dq_i$ adds $4c/M^2+4b_R/M^4$ to A and $(c+\eta_i)/M^2+2b_R/M^4$ to each B. Thus

$$\widehat B_D-\widehat B_i=B_D-B_i+(\eta_D-\eta_i)/M^2.$$

Common k, c and curvature square terms disappear. Only the combination is on-shell invariant under field redefinitions. Unequal overlaps, additional contacts, noncanonical legs and propagating light modes can change this comparison.

**What nullity buys.** For $Z(q,\chi)S+\theta(q,\chi)P$ the direct mixed mass term vanishes. A photon perturbation still gives $q(Z_q\delta S+\theta_q\delta P)$, and likewise for the axiodilaton $\chi$. For example $Z=1+g_1 q+g_2\chi$ gives two nonzero mixings through the same photon. A term $T^{ab}\partial_a q\partial_b\chi$ even allows direct kinetic mixing. In the stated D4 truncation there are no varying background scalars, no such mixed kinetic entry, and the probe Maxwell coupling is position independent. Conformal homogeneity on the massless one-scale Coulomb ray removes radial dependence and vector/hyper separation removes ND dependence at two derivatives. In the classical pullback the axiodilaton is constant in position and the displacement kinetic terms are diagonal at the vacuum. Thus the scalar ports decouple linearly in these models even while the photon can convert. Nullity alone is insufficient. See [matching.py](matching.py) and the [solver witnesses](solver.log).

## Massive sectors and recoil

Use $r=N+1$ physical branes, rank r, gauge group USp$(2r)$, four full fundamentals and one antisymmetric including the free singlet. The background symmetry is USp$(2N)\times U(1)$ for positive N. Convert the antisymmetric tensor into an endomorphism by the inverse symplectic form. On the covering space DD eigenvalues occur as $(a_i,-a_i)$ and ND eigenvalues as $(y_i,y_i)$. The physical kinetic norm is the half-trace, hence $\sum_i dy_i^2$ after common normalization. Probe label 0 has $a_0=f$, stack $a_i=0$. All charges and mass derivatives use the same canonical units.

* Long roots $\pm2e_0$ see no ND difference. They give one charged W pair. The four fundamentals give eight charged Abelian hypers, independent of ND because the D7 fills those directions. Their electromagnetic coefficients in thirds are 10 and 8. The combined contribution to the probe vector and radial DD is 6. This uses the [LAW-0137 determinant](../LAW-0137/README.md) and [Agent B's independent spin kernels](e1_kernels.log). With $m=|Q_0| f$ the four external charges cancel the fourth mass power.
* For each stack label the two short sectors have DD charges $e_0\pm e_i$. In the parent quadratic adjoint operator a root and its distinct orientifold image are interchanged by the projection. The insertion of that interchange in the trace of the block diagonal log is zero. Half the parent trace leaves one complete maximally supersymmetric charged pair per orbit, W plus two hypers, coefficient 4. This argument needs paired blocks, no insertion mixing them, and the projected parent couplings. It cannot be applied to a fixed long root. The ND gradient in **both** short sectors is $d(y_0-y_i)$. Minimal covariant derivatives of the covering theory fix these differences. Within each maximally supersymmetric block the two-scalar stress and photon quartic have the same coefficient by the forward Ward relation below.
* Light stack fields have no probe charge in the one-loop determinant. A Cartan calculation is a bookkeeping device. Only neutral physical singlets are used as external states of the unbroken stack. The charged components of the antisymmetric connect the probe doublet to the stack. The two block traces give the free translation and a traceless relative singlet. The remaining traceless stack block carries stack quantum numbers.

Consequently, in canonical coordinates,

$$\bar B_D=6e_0 e_0^T+4\sum_{i=1}^N\sum_\pm(e_0\pm e_i)(e_0\pm e_i)^T,\qquad
\bar B_Y=8\sum_{i=1}^N(e_0-e_i)(e_0-e_i)^T.$$

The first is diagonal with entries $8N+6,8,\ldots,8$. The second is the Laplacian of a star with edge weight 8. In the singlet subspace $(y_0,\sqrt N\,y_s)$ its matrix is $8\left(\begin{smallmatrix}N&-\sqrt N\\-\sqrt N&1\end{smallmatrix}\right)$. Write $\mathbf 1$ for the all-ones vector. Its orthonormal modes are

$$C=\mathbf 1/\sqrt{N+1},\qquad R=((N+1)e_0-\mathbf 1)/\sqrt{N(N+1)},\qquad
\bar B_C=0,\quad \bar B_R=8(N+1).$$

At N=0 only C exists. For positive N the near-horizon interacting theory omits C. The factor $1+1/N$ comes from the kinetic norm of the relative coordinate. The stack contribution is essential even at large N when subtracting two extensive responses.

**Independent normalization.** [Kuzenko, McArthur and Theisen §6](https://arxiv.org/pdf/hep-th/0210007) give the normalized traceless direction and mass eigenvalues, with their rank equal to r. [Buchbinder and Pletnev Eqs. 4.10–4.12 and example (ii)](https://arxiv.org/pdf/hep-th/0611145) provide an independent route to the two-hyper contact. Their hyper-dependent kernel has $4(r-1)$ contributing roots and mass combination $|W|^2+r|q|^2/(r-1)$. Expanding $\mathrm{Li}_2(X)+\ln(1-X)-\ln(1-X)/X$ gives $1+X/2+O(X^2)$. Only the linear term in X contributes at two external hyper legs. Relative to a single maximally supersymmetric pair of two roots with unit mass ratio this gives

$$\bar B_R=4\,\frac{4(r-1)}{2}\,\frac{r}{r-1}=8r.$$

This uses the on-shell low-energy superspace term and the same pair normalization. The references supply prior effective actions. The phase comparison here is an application. The superspace formula for the hyper-dependent sector does not count the pure vector long and fundamental pieces.

When C is retained, $e_0=C/\sqrt{N+1}+\sqrt{N/(N+1)}R$. An initial probe amplitude has return coefficient and complementary flux

$$U_{00}=\frac{1+N e^{8i(N+1)\xi}}{N+1},\qquad
1-|U_{00}|^2=\frac{4N}{(N+1)^2}\sin^2(4(N+1)\xi).$$

This is coherent redistribution. The weighted stack flux restores unity. At N=1 complete transfer occurs at $\xi=\pi/16$ and the return phase is undefined there. At zero fluence the derivative of its phase is $8N$, giving the fixed-probe gap +6. A physical clamp would be a separate external resource. Removing C leaves only R with DD minus R slope **−2**. Absolute drifts are positive in both interacting channels. The sign difference entails no superluminal advance claim.

## Which part is protected?

For the regular supersymmetric forward contact of two massless multiplets with noncollinear momenta p and k, contract the conserved supercharges with the spinors of k. On the k leg the contraction vanishes. On the incoming and outgoing p legs it acts as the same nonzero spinor bracket times the supersymmetry oscillator. The forward map therefore commutes with both creation and annihilation operators on the p multiplet. It is scalar within each irreducible oscillator representation. With parity-even elastic amplitudes and helicity conservation the conjugate photon copies give the same coefficient. This argument assumes supersymmetric subtraction of light singularities, no extra degenerate copies mixing the chosen state, and the local forward limit. It transfers a photon to DD for fixed target and, with extended supersymmetry, to the hyper in each maximal block. It does not turn a generic separate hyper into a vector partner. In particular the real radial contact $D(\partial x)^4$ contributes $4D$ in the mixed forward normalization, from expanding around a null scalar gradient. Hence $4D=B_D=A$.

For [Komargodski and Schwimmer Eqs. 2.13–2.14](https://arxiv.org/pdf/1107.3987), $\tau_{\rm WZ}=-\ln(1+x/f)$ gives $D=2\Delta a/(16\pi^2 f^4)$ in the single-dilaton on-shell sector. Here $a_{\rm hyper}=1/24$. With the Ward assumptions and full IR subtraction, $\bar A=8\Delta a$. [Aharony and Tachikawa §§4–5](https://arxiv.org/pdf/0711.4532) subtract the free overall parallel motion. Restoring it gives $a_{\rm full}(n)=dn^2/4+(d-1)n/2$ with $d=\Delta_u$. Use $a_{\rm full}(0)=0$. The one-out subtraction removes the rank N theory and a free probe vector plus hyper, $a=1/4$.

$$8\Delta a=8[a_{\rm full}(N+1)-a_{\rm full}(N)-1/4]=4dN+6(d-1),\qquad
d=\frac{2\pi}{2\pi-\delta}.$$

At N=0, comparison to the free ND translation in the full rigid theory gives exactly the residual below, provided the rank-one flow has just the stated IR fields. Removing that singlet leaves no such comparison. The anomaly sign constrains A in a nontrivial unitary conformal flow. In rank-one maximally supersymmetric Yang–Mills viewed as an eight-supercharge theory, $\Delta a=1/2$ and all scalars of the Abelian multiplet share the response. This alone defeats an unrestricted positive splitting theorem.

| Stack | d | Deficit / π | Residual $6(d-1)$ | Relative gap if $s=0$, N≥1 |
|---|---:|---:|---:|---:|
| H0 | 6/5 | 1/3 | 6/5 | −18/5 |
| H1 | 4/3 | 1/2 | 2 | −10/3 |
| H2 | 3/2 | 2/3 | 3 | −3 |
| D4 | 2 | 1 | 6 | −2 |
| E6 | 3 | 4/3 | 12 | 0 |
| E7 | 4 | 3/2 | 18 | 2 |
| E8 | 6 | 5/3 | 30 | 6 |

The last column assumes canonical singlet kinematics, a decoupled translation and $\bar B_{00}=4dN+s$ with zero s. In general the gap is $2d-6-(1+1/N)s$. Only the D4 one-loop value of s was computed here. A local eight-supercharge rival changes the coefficient of $\int d^{12}z\,du_{\rm harm}\,X$ for the relative hyper in the cited superspace patch. Its coefficient can start beyond one loop, vanish at the weak cusp and remain of order one at large N. It vanishes on all pure-vector tests and respects free translation. This is an on-shell local ambiguity. A full nonlinear superconformal, duality and UV completion of the rival remains open.

## Stable charge test

For a projected determinant of the stated type write $x_j=Q_j\cdot e$, $y_j=Q_j\cdot n$. The diagonal difference is $\sum_j w_j x_j^2(x_j^2-y_j^2)$. Varying a single positive weight while fixing the rest proves necessity of $|x_j|=|y_j|$ for each charged state. Sufficiency follows term by term. Independent multiplicities suffice. Correlated weights 4 and 1 with charge projections (1,2) and (2,1) instead cancel two nonzero differences. Moreover $Q=(1,1)$ gives equal diagonals on the coordinate axes but the matrix $QQ^T$ has eigenvalues 0 and 2. For propagation also require invariant polarizations in the canonical kinetic metric or diagonalize the entire symbol. A charge vector on the vector branch cannot simply be reused as the derivative of the ND mass. The image sectors above exhibit the difference.
