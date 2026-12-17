# Charged loops give a photon at the symmetric saddle

**Conditional result.** Even with zero bare Wilson coefficient, the leading large-N determinant gives positive stiffness to every fine plaquette, a transverse gapless mode with speed 1 and positive residue at fixed m after large-N scaling. Fine vector modes hidden in a coarse cell alter the first dispersion correction. At m=.1, β₀=0, accounting for these modes changes the predicted axial photon coefficient of $p^4$ in $E^2$ from −.00693 to −.01865. The charged saddle pole has a positive coefficient. No common cone across all scales or finite elementary coupling as N tends to infinity is established.

[Plan](plan.md) · [Dispersion extension](extension.md) · [Integral](acoustic.log) · [Finite cells](cell.log) · [Fine modes](optical.log) · [Checks](cross.log) · [Dispersion](jet.log)

## Which charged paths matter?

Use N copies of two complex unit charges at the translation-invariant symmetric saddle with the [positive center construction](../../LAW-0189/fields.md). Set the link phase to $\theta=A_\mu/2$ at the midpoint of a fine link in coarse units. At zero neutral auxiliary field the leading gauge action per replica is

$$
 \Gamma=\beta_0\sum_f(1-\cos F_f)+2\,{\rm Tr}\log(dI-K),\qquad
 d=m^2+1.5,\quad K=\sum_{S\subseteq\{0,1,2,3\}}\frac{1.5\,2^{|S|}}{81}B_S^\dagger B_S .
$$

Here f labels fine plaquettes and $B_S$ averages all $2^{|S|}|S|!$ signed shortest paths from an S-center to corners. The empty term cancels an extra diagonal. The neutral off-diagonal field has no Hessian mixing with A by relative flavor symmetry. A charge-even density field also has no linear mixing by conjugation symmetry. This applies to the bounded σ construction at the zero saddle, and conditionally to a stable symmetric conventional decoupling at the same gap. An unstable saddle cannot be validated by this calculation. Gauge fluctuations and scalar self-energy corrections require higher orders. One-copy observations at β=2 or 4 do not measure this saddle.

Each $B_S$ is a contraction by convexity and translated incidence, so $\|K\|\le1.5$. For m>0 the logarithm expands absolutely per cell. Every term in the difference from trivial links is a positively weighted $1-\cos\Phi$ of a closed walk. In particular the n=1 term of $-2\sum_{n\ge1}{\rm Tr}(K/d)^n/n$ includes any elementary plaquette. Start from its vertex with the fewest odd coordinates in fine units. Reach it from a corner by a shortest prefix along the odd spectator axes. Take the two possible final steps around the square in opposite orders. Both paths end at the same center. These ordered path pairs and their reversals are distinct for distinct elementary squares on large boxes. Thus

$$
 \Gamma(A)-\Gamma(0)\ \ge\
 \left(\beta_0+\frac{1}{124416d}\right)\sum_f(1-\cos F_f).
$$

The smallest two-order coefficient $4w_k/[d(2^kk!)^2]$ for k=2,3,4 occurs at k=4. Equality of plaquettes still allows global holonomies on a torus. The same bound survives for a fundamental unitary color multiplet replacing $1-\cos\Phi$ by $\Re\,{\rm tr}(I-U_{\rm loop})$ and expressing the bare coefficient in the same trace convention.

## Eliminate the extra modes

At positive m the geometric suppression of walks in n dominates powers of the length, giving analyticity around zero momentum. At coarse q the fine vector has 16 Fourier labels $q+2\pi K$ with K a four-bit mask, reusing the letter K. In each label the exact gauge gradient is proportional to $4\sin[(q_\mu+2\pi K_\mu)/4]$ componentwise. The path action is invariant under all site gradients, including fine ones. The Hessian annihilates them independently. In infinite volume the acoustic block K=0 consequently has no constant mass matrix. In every K≠0 sector the curl bound gaps the transverse fine components. Work on their quotient by exact gradients.

A reflected link component μ in the K sector is odd under its own reflection for $K_\mu=0$, even for $K_\mu=1$, because the midpoint carries a phase $i^{K_\mu}$. Other reflections act evenly. In a mixing term between acoustic i and optical μ, a linear polynomial respecting reflections is possible only for the all-even optical character and then has form $a_i q_i$ in column i. Multiplying by the acoustic gradient gives $\sum_i a_i q_i^2=0$ for all q. Thus each coefficient vanishes. Constant mixing is excluded by the same Ward identity. The gapped block contributes first at fourth order by Schur elimination. For the acoustic Hessian, signed permutations give diagonal terms $a q_i^2+b\sum_{j\ne i}q_j^2$ and off-diagonal $c q_i q_j$. Ward gives a=0, c=−b. Restoring N,

$$
 \Gamma_{\rm phys}^{(2)}(q)=NZ(q^2 I-qq^T)+O(N|q|^4),\qquad Z=\beta_0+\kappa(m)>0.
$$

The Wilson part contributes $16\sin^2(q/4)$ per axial gradient times its coefficient. Analytic continuation at fixed m gives $E^2=p^2+O(p^4)$ and residue $1/(NZ)$ for the transverse potential. A curl readout has additional momentum factors. This establishes local pole stability and global Euclidean quadratic stability. It does not exclude other singularities of an arbitrary real-time continuation.

## Finite determinant and contact

Take transverse i and momentum $q e_j$ with $i\ne j$. Write x,y for the corresponding internal momenta and $R=(2+\cos k_2)(2+\cos k_3)/9$ for the other two. Set $a=(2+\cos x)/3$, $b=(2+\cos y)/3$, $H=m^2+1.5(1-abR)$, $s=\sin(x/2)$ and $c=\cos(y/2)$, $c_\pm=\cos[(y\pm q)/2]$. A path using i and j has the i-step equally likely before or after the j-step. The phase at that step sees either the j-coordinate of the center or of the corner. Differentiating the average and then its norm gives the vertex and mixed contact

$$
 V_q=\frac{\sin x}{6}R\,[1+(c+c_+)^2/2],\quad
 W_q=R\cos x/6+\frac{2R}3\left[(1-s^2)c^2/2-s^2((c+c_+)^2+(c+c_-)^2)/16\right].
$$

The scalar term is $2\int [W_q/H-V_q^2/(H H_+)]$ over normalized Brillouin measure, $H_+=H(k+q)$. At q=0, V and W become x derivatives of H. The difference integrates to zero by periodicity. Dropping W gives a spurious negative mass term, −.05603234 at m=.1. At finite volume a constant twist is physical. The [direct test](cell.py) therefore uses nonzero quantized momenta. It assembles the coordinate-space center matrix, computes log determinants at two amplitudes using evenness under conjugation and checks a random gradient both with and without applied field. Eight axial and diagonal probes on $3^4,4^4$ at m=.1,.05 agree with the discrete momentum sums within $3\times10^{-8}$ absolute. Three further probes superpose all eight transverse masks.

Shift the exchange integration to $k\pm q/2$. The q² terms in V and W are $V_2=-R\sin x\,c^2/48$ and $W_2=-Rs^2(1-3c^2)/48$. Thus

$$
 \kappa=2\int\left[\frac{W_2}H-\frac{2 V_0 V_2}{H^2}
 +\frac{V_0^2(H H_{yy}-H_y^2)}{4H^4}\right].
$$

The [integral](acoustic.py) uses Gauss–Legendre on each positive half-range after $k=\pi t^2$. The 40-to-56 change is below $1.1\times10^{-10}$. In the infrared $H\sim m^2+k^2/4$. With $V_0\sim k_i/2$ the logarithmic term uses $\langle k_i^2\rangle=k^2/4$, $\langle k_i^2 k_j^2\rangle=k^4/24$. It gives $\ln 2/(12\pi^2)=.00585254$ per halving versus the last observed increment .00585052. The held-out extrapolation .03727476 misses by .10% of the increment, passing the 2% gate. Refinement is a diagnostic, without rigorous integration bounds.

| m | κ | N times residue at β₀=0 | At 2 | At 4 |
|---:|---:|---:|---:|---:|
| .1 | .01976533 | 50.5936 | .49511 | .24877 |
| .05 | .02558584 | 39.0841 | .49368 | .24841 |
| .025 | .03143030 | 31.8164 | .49226 | .24805 |
| .0125 | .03728081 | 26.8234 | .49085 | .24769 |

A 10% enhancement of the bare magnetic weight gives $c_\gamma^2=(1.1\beta_0+\kappa)/(\beta_0+\kappa)$, speed 1.04834 at β₀=2, m=.1. The scalar saddle is unchanged at this order. The common axes do physical work. The induced sector screens. With fundamental generators its color Hessian is multiplied by $\mathrm{tr}(T^aT^b)$. A positive scalar logarithm alone cannot supply antiscreening. Neither confinement nor nuclear binding follows. For fixed charge normalization the effective coupling falls with N and with the growing logarithm.

## Axial dispersion, including optical admixture

Take $q=(0,p,ip,0)$ in order (polarization, space, Euclidean time, spectator). Reflection in the polarization direction leaves a closed odd subspace of eight modes, all polarized along the same axis with masks not containing it. The other 56 components are even. Within this block let M be the scalar Hessian at zero q, L the column of p² coefficients mixed with the smooth mode when q is along space only, P the mask interchange of space and time, and $D=(I-P)L$. Reflection in each of those two directions excludes a mixed derivative for these polarizations. The optical block U at zero is the nonzero-mask restriction of $M+16\beta_0\,{\rm diag}(|K|)$, with mask Hamming weight $|K|$. If Y is the unrelaxed scalar coefficient on the stated complex ray, the pole obeys

$$
 E_\gamma^2=p^2+\frac{Y-\beta_0/24-D_{\rm opt}^{T}U^{-1}D_{\rm opt}}{\beta_0+\kappa}\,p^4+O(p^6).
$$

The minus sign follows by eliminating gapped coordinates in the quadratic action. The bare Wilson term uses the Taylor expansion in both axes. The series is local below the charged cut, with no claim of uniform accuracy at fixed p as m goes to zero.

[Optical assembly](optical.py) sums over the spectator subset S of a face containing the polarization axis. At the polarization step the mask contributes a minus sign for each masked active direction in S not yet traversed from center to corner. Assign each step an independent uniform priority. The mean mask sign is $t(S,K)=\int_0^1(2z-1)^{|S\cap K|}dz$, conditioning on polarization priority z. For the contact of K and J use their symmetric difference. If the external momentum axis j is active then the weighted contribution of paths with j already traversed is $\int_0^1 z(2z-1)^a dz$ where a counts the other active mask bits. In the code b denotes this moment. A sign error for odd a in the initial implementation was corrected by integrating the priority explicitly. The high-resolution mixed coefficients agree at the displayed precision.

The [independent check](cross.py) enumerates complete permutations and compares both the optical block and its mixed gradients. At 14 integration nodes per axis with step .001, the first mixed gradient differed by $2.96\times10^{-7}$, missing the $10^{-7}$ cross-check. Raising to 24 nodes and halving the step reduces the discrepancies below $10^{-9}$.

For [the fourth-order expansion](jet.cpp) use ordinary Taylor jets in p, recomputing the full inverse denominator. With both external axes active write their initial cosine factors as X,Y and final as M,N. Permutation averaging at the polarization step gives $(2XY+MY+XN+2MN)/6$. With just one active use $(X+M)/2$ or $(Y+N)/2$. The contact integrates the square of the average. The exchange vertex multiplies it before squaring by the sum of initial and final products, as implemented independently in [the cell check](cell.py). Only even powers of each component survive the real fourth-order coefficient on this ray. Grids of 20,32,44,60,80 nodes show large initial cancellation errors. The lightest raw term moved from +.13784 at 20 nodes to −.000144379 at 80. The last change was below $8\times10^{-9}$.

| m | Photon quartic β₀=0 | At 2 | At 4 |
|---:|---:|---:|---:|
| .1 | −.018655 | −.041327 | −.041496 |
| .05 | −.014771 | −.041211 | −.041437 |
| .025 | −.012117 | −.041093 | −.041378 |
| .0125 | −.010239 | −.040975 | −.041318 |

For the free charged saddle put $M=2\,\mathrm{asinh}(m)$, $C=\cosh M$, $S=\sinh M$. Expanding the face pole along an axis gives squared speed $M(C+2)/(3S)$ and quartic $(C+2)[(C+2)S-M(1+2C)]/(36 S^3)$. The bracket starts at zero and its derivative is $2S(S-M)>0$. Likewise $M(C+2)-3S$ starts with zero value and slope, with second derivative $MC-S>0$. Thus the charged squared speed exceeds 1 at every nonzero mass and the quartic has opposite sign to the numerical photon predictions. This tests the equal-sharing free edge via $2E(p/2)$ too. A bound-state branch requires a separate pole calculation.

**Time and length.** The transfer axis, step, half-link spacing and momentum calibration are inputs. Loop records alone do not select either unit. A fundamental metric yielding these records remains possible.

Run bash induced/replay.sh from the study. [Lean](Gauge.lean) and [Z3](guard.py) check cleared curl, Ward, plaquette, mixing, sign and dispersion implications. Loop convergence, continuation and quadrature are separate analytical and numerical steps.
