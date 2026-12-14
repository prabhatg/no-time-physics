# Is the split photon response physical?

**VERIFIED scope.** [LAW-0164](../LAW-0164/thresholds.md) supplies the single visible E₈, SU(4) witness, Wilson choice (10,01) and hidden 012. The starting point retains three families, four rank-three holomorphic blocks, one weak pair, no light triplets and dimension-five ranks (2,0,0). Soft B−L breaking and lepton mixing remain open. For the leading shift directions the visible anomaly row is proportional to $(N,W,E_\gamma)=(1,1,8/3)$. Both linear Kähler coefficients vanish. See the [full matching equations and electroweak test](anomaly/README.md).

**VERIFIED differential weights.** After rephasing consistently, the nonuniversal photon and weak parts for a unit split triplet are −2 and −1 relative to color, zero for a complete common five-plet, and 2 and 0 for a charged singlet mass winding. The movable massive triplet is demonstrated off Δ. On protection the color function $T=w_0\ne0$ has its apparent zero on a singular locus. A regular factor absorbs its logarithmic slope. A nonzero invariant triplet correction there remains **UNRESOLVED**, as do regular tower and soft terms. With susceptibility $(75\,{\rm MeV})^4$, no curvature cancellation and $3\bar M_P^2H_0^2=2.5\,10^{-11}{\rm eV}^4/0.7$, a Hubble-light field needs $|N|/(f/\bar M_P)\le H_0\bar M_P/\sqrt{\chi_{\rm QCD}}<6.134\,10^{-22}$ [bounds](joint.log).

## The actual flavor tangent

**VERIFIED calculation.** [frame.py](frame.py) reads [Dirac matrices](dirac.csv) and [jets](jets.csv) from [LAW-0163](../LAW-0163/flavor.py) and [thresholds](threshold.csv) from LAW-0164. Remove d₁ by Δ and eliminate w₀ by h. Ten shape directions have zero Dirac jets in this frame. For the nine complex bundle directions use axes 1 and $J=i\sqrt3=1+2\zeta_3$. Write $\mathrm{Tr}(Y^{-1}dY)=a+bJ$. The two phase slopes divided by √3 are b and a. All protected traces were recomputed. In a frozen bare frame with fixed Higgs VEVs let U,D,L be the up, down and charged-lepton phases and τ the triplet phase. For either weight ω=0 or 1 the map $N=U+D+\omega\tau$, $3E_\gamma=8U+2D+6L+2\omega\tau$ has rank two. [Explicit color-null directions](frame.log) change other observables.

**VERIFIED conditional test.** With trial identity kinetic metrics ask whether
$$
dY_k+s_kY_k+A_{\rm left}Y_k+Y_k A_{\rm right}=0
$$
on all four blocks with anti-Hermitian generators for Q,u,d,L,e,N and common left generators within each sector. Transposition on the left spans the same space. This tests masses and mixing simultaneously. With real scale corrections $s_k=0$, let B contain generator columns and Tᵧ the bundle derivatives.

| Sector | rank B | rank Tᵧ | rank joined | Surviving real bundle dimensions |
|---|---:|---:|---:|---:|
| Quark | 26 | 18 | 36 | 8 |
| Lepton | 26 | 18 | 36 | 8 |
| Both | 52 | 18 | 70 | 0 |

**VERIFIED.** The last column is $18+\mathrm{rank}\,B-\mathrm{rank}[B,T_y]$. The joint ranks agree over the rationals and modulo 1000003 and 1000033. The one-dimensional stabilizer per sector gives the scalar commutant used in the anomaly audit in this metric. Independent left rotations testing only singular values leave six joint directions. A common scale or two Higgs scales paired as (Qu,LN) and (Qd,Le) leave zero with shared rotations.

**VERIFIED exploratory counterexample.** Four independent block normalizations restore two real directions with a rank-two phase response. [Exact witness](witness.csv) selects $(N,E_\gamma)=(0,\sqrt3)$ per coordinate unit with a w₁ adjustment setting $dw_0=dT=0$. The required corrections are approximately −0.07231, −0.19547, −0.17283, −0.05105 in Qu,Qd,Le,LN order. CSV order is nine generator coefficients per species in frame.py loop order, scales, tangent and shape adjustment. The result is local and lacks canonical normalization. A mere variable substitution shifts the bare angles by the Jacobian and cancels the apparent signal. **UNRESOLVED** Physical metrics, finite symmetry, weak phase and radiative stability. The ten shape directions could change physical normalizations or regular terms.

## A global constraint missed by the tangent

**VERIFIED within the charge hypothesis.** For a 2π compact shift with the standard quotient and ordinary charge spectrum, [Reece Eqs. 4–5](https://arxiv.org/pdf/2309.03939) gives $k_G=N$, $k_F=E_\gamma/2$ in our convention, with $2N/3+E_\gamma/2$ integral. Integer windings in the displayed mass spectrum also give this directly. Fractional states, mixed counterterms and extra gauge factors require their own global analysis. At zero color the total photon weight is even. A constant unit weight **per potential cycle**, as in the frozen history, needs an even number of cycles per compact period. The one-cycle interpretation is **REFUTED** under these hypotheses. A local periodic slope need not be quantized and generally fails the constant-response test.

**VERIFIED winding obstruction.** If an invertible leading mass block is independent of the shift and $\sup\|M_0^{-1}\delta M(b)\|<1$ along its closed orbit, the homotopy $M_0+s\delta M$ stays invertible by the geometric series. Its determinant winding is zero. This assumes a global frame, fixed bare terms and no anomalous holonomy. Small singular values can invalidate the bound.

**CONDITIONAL constructive rival.** Give an entire eᶜ column the phase $\exp(2\pi i b_1)$, keeping the bare photon term fixed. A shift plus the opposite eᶜ rotation leaves the Yukawa coupling invariant. This gives (0,0,2) per b₁ period without changing singular values or mixing. In the real-mass basis the Jacobian produces the soft photon coupling. QQQL uses no eᶜ. If soft terms and all other interactions respect the nonlinear symmetry up to total derivatives, perturbative vacuum graphs cannot see a constant phase. A generic tangent lacks this protection. Mixed B−L, Abelian and gravitational anomalies require matching. A holomorphic $\exp(-2\pi T_1)$ would give the **opposite** phase with magnitude about 0.000188 in the equal-area example. Its rolling orientation must be reversed. No such dominant column is derived. [Combined trajectory](potential.md).
