# Which threshold does the bicubic supply?

**VERIFIED choice.** On the smooth free bicubic with quotient group ℤ₃² take the LAW-0157 visible rank-four kernel, Wilson colors 10 and weak 01, and LAW-0159 hidden SU(2) monad 012 with no hidden Wilson action. [Input conventions](../LAW-0157/geometry.md) · [Hidden anomaly and slope argument](../LAW-0159/physics/hidden-review.md) · [Reconstructed charges](hidden/README.md). This is a classical large-radius, anomaly-matched bundle configuration at equal polarization. Its hidden algebra is E₇. The D₄ comparison uses a possible Higgs branch of the same model.

**UNRESOLVED scope.** A stabilized quantum vacuum, local corrected metric, supersymmetry breaking and normalized masses. Three families, four holomorphic Dirac ranks of three, one weak pair, no light colored pair, gauged B−L and dimension-five ranks (2,0,0) apply at the original witness. Nothing here removes QQQL, selects h and Δ dynamically or removes lepton mixing from soft B−L breaking.

## A discriminant with a physical consistency test

**VERIFIED.** Let $R_t(f)$ be the character-t multiplication relations in the 40 slots of the symmetric square of the monad target. For the two colors and weak characters the ambient relation rank is 39. If $q_t$ spans its kernel, the remaining hypersurface relation gives the scalar $F_t(P,f)=q_t[P\,U_t]$, where $U_t$ is the character bilinear in the orbit convention. Divide by the coefficient of $w_0$ where nonzero. The normalized weak and color functions are H and T. Over the open rank patch the remaining complex is a one-dimensional map after splitting invertible blocks. Its first derivative at a simple zero is the connecting map on the corresponding pair. This fixes the order of a holomorphic mass zero up to an undetermined nonvanishing factor.

**VERIFIED negative result.** [Exact calculation](color.log) returns $T_{10}=T_{20}=w_0$. This persists locally for Δ=0 maps in the gauge $c_1=d_1=0$ where each color dual is one-dimensional. Diagonal evaluation annihilates the relations in the second target squared since every second-row entry vanishes there. Its two nontrivial Fourier components span the respective duals. Multiplying by the color bilinear evaluates P there. But $w_0=0$ puts all three diagonal vertices on X. They are fixed by the phase generator. In affine coordinates centered on each vertex every linear monomial has nontrivial phase, so all first derivatives vanish. The monad also loses rank there. **REFUTED** A regular isolated color-pair threshold at this divisor in the protected patch. Deeper rank jumps remain open.

**VERIFIED differential.** Fix $w_{11}$, eliminate $w_0$ by H and differentiate $R_t\,\delta q_t=-\delta R_t\,q_t$ in the orbit basis, checking every row. [Table](threshold.csv) records 20 directions in the basis $1,\zeta_3$. On the 19 preserving Δ and H, $\delta T=\delta w_0$. The transverse $d_1$ coordinate adds $82398802/173$ to this differential. In a preliminary computation the two unnormalized derivatives disagreed along this coordinate. Fixing the $w_0$ coefficient removes the difference. A rescaling by a unit changes the regular logarithmic derivative. Thus even the nonzero $d\log T$ at the protected witness is not an invariant physical mass response.

**VERIFIED comparison off protection.** Change only the bundle entry $d_1$ from 0 to 1, so Δ=−1. Keep $w_2,\ldots,w_{11}$ fixed. Solving H=T=0 gives
$$
(w_0,w_1)=(-404798653511,1960637591954)/742809 .
$$
[Computation](jump.py) · [Log](jump.log). The two rows are independent and agree in each conjugate pair after normalization. The jumps in lexicographic character order are (0,1,1,1,0,0,1,0,0). All four weak Dirac matrices have rank three. There is one additional vectorlike color pair. The two characters are the two ends of a single mass. Along H, varying $w_1$ by s and $w_0$ by $-H_1 s$ gives $T=(T_1-H_1)s$ with nonzero coefficient. Thus a nearby punctured family gives a movable massive pair with the same four ranks.

**VERIFIED consistency.** At both shapes and at 10009 and 10039, all 36 possible fixed points are absent. Singular checks smoothness, visible surjectivity and three tests for simultaneous vanishing of two hidden column pairs on all nine charts. Projectivity lifts the empty bad loci to characteristic zero. The visible determinant test gives injective maps for ranks one and two and eliminates the dual rank-three case as in LAW-0157. For the hidden bundle any slope-nonnegative line candidate has both degrees between −2 and 2 by lifting to the rank-three preimage in the trivial middle term. Vanishing of the relevant first cohomology then lifts it to a section of that middle term. The only possible constant kernel is excluded by independence of the six bilinears. These open conditions persist locally.

## Wilsonian threshold and physical transfer

**VERIFIED universal part.** In the trace convention of [Lukas, Ovrut and Waldram](https://arxiv.org/pdf/hep-th/9808101) and [Eq. 6.16](https://arxiv.org/pdf/hep-th/9806051), the boundary linear Kähler coefficients are proportional to $c_2(V)-c_2(TX)/2$ and its negative without five-branes. Both vanish against both generators in this geometry. Opposite nonzero linear slopes, as assumed in LAW-0163, cannot come from this term.

**CONDITIONAL local one-loop functions.** Use $I_a=4\pi\Re f_a$, level-one normalization and $f_1$ for SU(5)-normalized hypercharge, so the physical hypercharge diagonal entry is $5 f_1/3$. Match at M, subtract the light running and work below the pair on the punctured comparison patch with $m_{\rm hol}=M\,u(P,f)T$, u a unit. For $a=(3,2,1,7)$ the calculable terms are
$$
f_a=S+0\cdot T_{\rm Kahler}^i+\mathcal F_a(T_{\rm Kahler},P,f,U_{\rm hid})
-\frac{(1,0,2/5,0)_a}{8\pi^2}\log(uT).
$$
Each triplet and antitriplet has fundamental index 1/2 and hypercharge magnitude 1/3. The weak pair stays in the light theory. At a massless point restore the pair explicitly. A set of additional isolated massive pairs would contribute log determinants with the corresponding indices. No second isolated pair is identified here. In the protected patch T is a unit, so its log cannot be separated invariantly from the regular term. [Kaplunovsky and Louis](https://arxiv.org/pdf/hep-th/9502077) explain the massive string contribution and the distinction between holomorphic and physical thresholds.

**CONDITIONAL hidden matching.** For E₇ with two 56s the coefficient in $I_7(Q)=I_7(M)+42\ln(Q/M)/(2\pi)$ is 42. If both take generic VEVs at scale V and leave only pure D₄, the D₄ function extrapolated back to M is $f_8^{\rm eff}=f_7+24\log(V/M)/(8\pi^2)$ up to finite matching and angular factors. This labels the unbroken so(8) algebra, not another E₈. [Exact orbit and scale tests](hidden/README.md).

**UNRESOLVED remainder.** Computing the regular $\mathcal F_a$ requires massive string or analytic torsion data and Wilson boundary conditions. Physical matching further requires field normalization, running, soft splittings and the two Abelian kinetic terms including mixing before B−L breaking. The formula isolates hypercharge in a fixed generator basis and presumes ordinary matching below that breaking. Include any correction in the physical residuals below. No total one-loop function has been evaluated. A local regular addition $\lambda(z-z_0)$ in an invariant shape chart leaves the value, spectrum and log residue unchanged but changes the slope. This is an inverse-problem counterexample within local effective actions, not proof that two string vacua realize arbitrary λ.

**CONDITIONAL transfer along any canonical path χ.** Primes denote χ derivatives. For fixed matching scale let $U=4\pi\Re S$, $\tau=\ln(M/m_{\rm phys})/(2\pi)$ and $D_a$ collect all remaining physical inverse-coupling corrections. Then
$$
d_e=-\alpha[(8U'+2\tau')/3+5D_1'/3+D_2'],\quad
d_g=-\frac{2\pi}{9}(U'+\tau'+D_3')+\frac{2}{27}\sum_{j=c,b,t}(\ln m_j)' .
$$
The coefficients follow from $I_\gamma=5I_1/3+I_2$ and continuous one-loop matching through the three heavy quarks. For a simple singular value $m_f$ of the running, normalized matrix $\mathcal M_f=v_f e^{K/2} C_L^tY_f C_R C_H$ with running included, $s_f=\Re(u_f^\dagger\mathcal M'_f v_{R,f})/m_f$. Here the two vectors are singular vectors, $C^\dagger ZC=1$. Thus $d_h=(m_us_u+m_ds_d)/(m_u+m_d)$, $d_\delta=(m_ds_d-m_us_u)/(m_d-m_u)$ and $d_l=s_e$. The [prior 720 derivatives](../LAW-0163/jets.csv) supply only the holomorphic part. Even changing $Z_{e_R}$ by $\exp(2\lambda\chi)$ at fixed reference normalization alters $d_l$ by −λ. **UNRESOLVED** A derived light eigenvector and absolute mass slopes.

## How precisely must two terms cancel?

**VERIFIED within the fixed-mass step model.** Set $D'_a=0$ and all fermion slopes to zero. With $\tau'=-(1+\epsilon)U'$ and $U'\ne0$,
$$
r=\frac{\pi(1+\tau'/U')}{3\alpha(4+\tau'/U')}=
-\frac{137\pi\epsilon}{3(3-\epsilon)} .
$$
Exclude $d_e=0$ when taking a ratio. A universal motion gives $137\pi/12$, a pure pair gives $137\pi/3$. Neither gives small r. Cancellation requires $m_{\rm phys}'/m_{\rm phys}=2\pi U'$ for **one** pair. The corresponding two-pair law of LAW-0163 used half this exponent per equal-scaling mass. Even zero residual strong running leaves $d_e=-2\alpha U'$.

| VERIFIED test | Allowed fractional mismatch ε, rounded |
|---|---:|
| Requested absolute r below 0.08 | (−0.001674, +0.001672) |
| Small Ti–Pt band at the specified benchmark | [−0.0003113, +0.0002506] |
| Second Ti–Pt band, removed by either torsion comparison | [−0.014552, −0.013985] |

**CONDITIONAL measure.** The surviving total fractional width is about 0.000562. For a symmetric tolerance around perfect alignment use about one part in 3990. These quantify a derivative mismatch, not a prior probability. [Z3 tests](tests.log) certify bounds using π enclosures and slightly expanded rounded force intervals. [Charge audit](force/README.md) explains why |r| below 0.08 alone fails as a free-fall test. Varying masses, smaller coupling, range or screening change the inference. No tested geometric identity links the regular threshold to the dilaton derivative.

## A direction whose normalization is fixed before looking at drift

**CONDITIONAL dilaton test.** The [classical metric](../LAW-0163/dynamics.md) gives $\chi=\tfrac12\log(\Re S/S_0)$, so $U'=2U$. Freeze other moduli. Assume tree matter metrics independent of S, a fixed Higgs VEV in Planck units and no additional wavefunction running. Then $e^{K/2}\propto e^{-\chi}$ supplies $d_l=d_h=d_\delta=-1$ and the same response for heavy quarks. Use a matching scale proportional to the string coupling in Planck units, $M\propto e^{-\chi}$, and hold the ratios of all other heavy masses to M fixed. These extra scaling assumptions do not follow from the cohomology. Neglect low-energy electromagnetic threshold changes including hadronic matching. Now the one-loop QCD relation $\Lambda_3\propto M^{7/9}(m_cm_bm_t)^{2/27}\exp(-2\pi U/9)$ includes the moving scale. At U=25,
$$
d_e=-400/411,\qquad d_g=-1-100\pi/9,\qquad
(d_g-d_l)/d_e=137\pi/12 .
$$
Thus the universal clock ratio survives a shared change of all mass scales while the absolute gravitational charge changes.

**REFUTED within these assumptions.** [Before-score design](dilaton.md) · [Exact bounds](dilaton.log). Without using any measured drift, the long-range model gives μ/α logarithmic slope 34.2066, C/Y=−3.66882, η of +0.002955, +0.007520 and +0.005480 for Ti–Pt, Be–Ti and Be–Al. The mean scalar acceleration dominates here. These are formal weak-potential force ratios for two-body exchange, outside any viable small-force fit. With V/M fixed on the hidden branch the putative positive fourth power has slope $-4-8\pi U'/b$, giving $\epsilon_V=287.6$ or 1362.1 at b=42 or 18. There is no self-consistent present slow-roll w prediction here. A free kinetic-only component instead has w=1. Light unscreened pure dilaton motion fails before a speed calibration. A massive or screened dilaton requires a different force analysis.
