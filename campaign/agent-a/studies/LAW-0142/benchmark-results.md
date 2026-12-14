# A · Closing the weak probe comparison

## Independent gauge-theory benchmark

Agent B proposed comparing [Kuzenko and McArthur, Eqs. 7.1–7.2](https://arxiv.org/pdf/hep-th/0310025) (KM). Use n for the SU(n) rank parameter, unrelated to the spectator count N. KM compare **hypermultiplet contributions**, with the vector sector common to both theories. Their footnote 7 explicitly drops regulator-dependent finite multipliers because only poles and large-n behavior were needed. The following finite numbers are our reconstruction. They are not values reported by KM for USp.

In units of $g_{\rm KM}^2\Upsilon/(4\pi)^4$, the two calculations agree as follows.

| n | 2n fundamental hypers | One adjoint hyper | Difference |
|---:|---:|---:|---:|
| 2 | −10 | −10 | 0 |
| 3 | −24 | −30 | 6 |
| 4 | −36 | −60 | 24 |
| 6 | −30 | −150 | 120 |
| 10 | 270 | −450 | 720 |
| 30 | 20010 | −4350 | 24360 |

[Direct calculation](su.py) · [Output](su.log) · [Inherited integrand](heat141.py)

**Components.** Take $\mathrm{tr}_F T^\dagger T=1$. Include the two orientations by summing ordered color entries. Per entry use half the Q kernel of LAW-0141 and three products of scalar orbital tadpoles from the hyper triplet potential. In Euclidean magnetic units, a neutral vector with opposite charged hyper lines gives −1. A charged vector with hyper charges x and y, vector charge $-x-y$, gives +3. With one massless hyper the latter follows separately by the massless integral. For $x+y=1$ the unequal formula before restoring $\Gamma(\epsilon)^2$, $d=4-2\epsilon$, is

$$\frac{\epsilon^2(1+\epsilon)}{\epsilon-1}
[XY-(1+2x)XZ-(1+2y)YZ],\qquad
(X,Y,Z)=((x^2)^{-\epsilon},(y^2)^{-\epsilon},1).$$

The sign and factor converting to KM are −1/2 from Euclidean continuation and $g_{\rm phys}^2=g_{\rm KM}^2/2$ using the real scalar normalization. This also calibrates the finite neutral term.

For each fundamental the unbroken generators have total weight $(n-1)^2$ and the broken ones $2(n-1)$. For one adjoint the charged subspace has dimension $2(n-1)$, neutral Casimir $n/(n-1)+(n-1)-1/(n-1)=n$. Each broken generator connects charged and neutral sectors with trace $2n$. Thus the two KM answers are $n(n-1)(n-7)$ and $-5n(n-1)$. Their difference is $n(n-1)(n-2)$. The full maximal parent including ghosts and vectors separately gives zero. The adjoint hyper term alone is nonzero. The n³ versus n² scaling agrees with KM. Take the low-energy limit before sending n to infinity since one charge goes to zero.

**Superspace reconstruction.** Use $z=e_a=\sqrt{n/(n-1)}$, $x=e_f=1/z$, $y=z-x$, and proper times $(a,b,c)=(s_2,s_3,s_1)$. Now $X,Y,Z$ denote the respective squared charges to power $-\epsilon$. Write $U=ab+bc+ca$ and $P=(zc+xa)^2(zc+yb)^2$. With exponential $e^{-x^2a-y^2b-z^2c}$, KM 5.23 and 5.31 integrate $cP/U^{3-\epsilon}$ and $P/U^{2-\epsilon}$ respectively. Call these $I,J$. The charged part per $n(n-1)$ is reconstructed as

$$8(1-\epsilon/2) I-4xyJ-
4\frac{\Gamma(3+\epsilon)}{2}\Gamma(\epsilon-1)\,Z\frac{x^2 X+y^2Y}{z^2}.$$

The contracted displacement pair in KM 4.14 and below 5.19 gives $d/4$. The coincident vector in 5.33 integrates $s^{4-d/2}$, giving $\Gamma(3+\epsilon)/2$ relative to four dimensions and the power of the vector mass. Keep the hyper tadpole's mass power too. The printed residues of I and J in our epsilon are $-(n-2)^2/(2n^2)$ and $2(n-1)/n$. The sum has zero residue and finite value −6. In the adjoint case the corresponding expression is $8(1-\epsilon/2)\widehat I-4\Gamma(3+\epsilon)\Gamma(\epsilon-1)/2$, with $\widehat I$ of 6.17 in unit vector mass. It also gives −6. Retaining only finite multipliers at d=4 changes finite remainders. KM Appendix A.4 uses a separate four-dimensional rearrangement giving −1 for its two-integral combination, whereas our continued combination gives −3/2. Equating those two prescriptions without further matching fails. The robust published comparison is the poles and rank dependence.

**Reduction.** For the master $I_D(A,B,C)$ of squared masses A,B,C with denominator $U^D$, let $J_j(A)=\Gamma(j-D)A^{D-j}/\Gamma(j)$ and $\Delta=4AC-(A+C-B)^2$. Momentum integration by parts on the first and third lines gives

$$\Delta\partial_C I_D=(A+B-C)(2D-3)I_D-2A[J_1(B)-J_1(C)]J_2(A)
+(A+C-B)[J_1(B)-J_1(A)]J_2(C).$$

Differentiate before setting $\Delta=0$. At fixed total order evaluate higher C powers first. The Taylor divisor is $k\partial_C\Delta-(A+B-C)(2D-3)$, nonzero as a rational function. This is a different recurrence from the equal-mass one in LAW-0141. Check against 15 equal-mass moments. The code rescales the charges to $(n-1,1,n)$ and compensates the extra inverse mass squared of J. At each frozen n the stripped charged expressions agree exactly in epsilon and the exponential mass factors. See also [collinear vacuum integrals](https://arxiv.org/pdf/2210.10593). The two evaluations share this new scalar integral reduction.

## How much does this validate?

In the USp calculation, the finite kinetic correction contributes $3\ln2/(1+2\ln2)=87.14\%$ of K. The long-root and fundamental logs carry weights +16 and −16 in the inverse coupling, the short pair cancels and the log of the mass ratio is $\ln2$. Thus $Z_F=Z_D=1+2g^2\ln2/\pi^2$ and $Z_Y=1$ through this order. Agent B's independent check agrees. Only the sum in physical canonical variables is invariant under a consistent change of coordinates. The 12.86% vertex now has a nontrivial SU(n) benchmark and [a crossed USp check](crossed.md). Neither independently verifies the complete orientifold projection in another gauge. In particular KM do not supply a USp number.

At fixed $\lambda=Ng^2$, $\delta_N/[-16(N+1)]=2\lambda(1+2\ln2)/(3\pi^2N)$ at this order. The leading planar contribution cancels. Where $2.58(N+1)g^2\ll4$ either sign of this correction would leave the origin gap negative. The calculated sign determines the direction. The threshold $\delta_N=4$ cannot be decided at order-one coupling by weak extrapolation.

## Finite-string crossing sensitivity

Use the [LAW-0141 matrix](../LAW-0141/strings.md), $s=g_s$, $D=4\pi r^2/s$. Retain DD $D+8N+F$ and shift the relative ND coefficient by $(N+1)x$ with $x=32(1+2\ln2)s/(3\pi)$, using $g^2=2\pi s$. This is a conditional insertion of the rigid coefficient. It multiplies the relative projector. The corrected ND block is $D\,\mathrm{diag}(1,0)+(8+x)\left(\begin{smallmatrix}N&-\sqrt N\\-\sqrt N&1\end{smallmatrix}\right)$. The zero satisfies

$$(F-Nx)(D+8N+F-8-x)-N(8+x)^2=0.$$

At $N=1,s=.01$ the initial root has $D=4.73690$, $F=5.97478$ and relative overlap squared 0.979430. Agent B's scalar prescription gives 0.0643546. The full projection gives **0.0642834** against **0.0613963** before insertion. Linearizing the projector result gives 0.0643101. Thus **0.061–0.064** summarizes truncation sensitivity, not a confidence interval. The upper ND polarization localizes on the probe when the disk dominates. The normalized gap then approaches positive F, while the rigid origin gives −2 before two-loop corrections.

For a separate small-s check set $r=\rho\sqrt s$. Expanding the threshold integral gives $F=6-(32\ln2/3)r^2+O(r^3)$. Indeed the Mellin transform of $\theta_4(0|iz/2)^4-1$ from the four-square series is $8\Gamma(t)(2/\pi)^t\zeta(t)\zeta(t-1)(1-2^{1-t})(2^{2-t}-1)$, continued to $t=2$. At leading order $D_0=2(4N+3)/3$, the upper vector is proportional to $(4\sqrt N,-3)$ and $\partial_D G=9/(16N+9)$. Hence

$$\rho_*=\sqrt{(4N+3)/(6\pi)}\left[1+s\left(\frac{x}{s}\frac{4N+3}{12}
+\frac{4\ln2(16N+9)}{27\pi}\right)+o(s)\right]$$

within this insertion model. It gives $r_*=0.06432$ at the example. [Eight checks](roots.log) use both direct diagonalization and the stable root formula. The rigid DRED and matched closed-length string coordinates must be matched at the same physical mass, flux and kinetic stiffness. Other surface contributions can enter the same order. The examples at larger Ns are arithmetic stress tests only.
