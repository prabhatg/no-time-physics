# Matching the four-photon slope

This is a candidate component calculation for the rigid theory. The following gives the integrand, moment reduction and normalization so that individual vertices can be disputed. An on-shell calculation with general soft momenta is still needed. No reference below supplies this particular answer.

## Fields and color

Use the massless D4 theory of [Banks, Douglas and Seiberg](https://arxiv.org/pdf/hep-th/9605199) with N additional coincident D3s. The group is $USp(2N+2)$ with an antisymmetric hyper including its singlet and four fundamental hypers. Normalize generators by $\operatorname{tr}_F(T^\dagger T)/2=1$. The probe Cartan has entries +1 and −1. The fundamental charge magnitude is g. In rank one the coupling with $T^3=\sigma^3/2$ would be $2g$.

Use the local [LAW-0139 action](../LAW-0139/modes.md) and absorb $16\pi^2 f^4$ into A and B. For tree-normalized backgrounds $m=g f_0$, $b=g B_{\rm mag}/m^2$, $y=\kappa |Y_0|^2/f_0^2$, $\kappa=(N+1)/N$. Only the probe carries flux. Masses squared in units of $m^2$ are $1+y$ for short probe roots, 4 or 0 for long roots, and 1 or 0 for fundamentals. Hold N fixed, $g^2(N+1)/(16\pi^2)\ll1$, external momenta much smaller than m and $|b|\ll1$. Extract a parity-even local vertex from the Euclidean magnetic action. Its application to the null pump requires the helicity and scalar Ward relations of the previous studies.

Reduce ten-dimensional super Yang–Mills for the 33 sector in background Feynman gauge. Use dimensional reduction (DRED), momenta in $4-2\epsilon$ dimensions, ten bosonic components before projection, a complex FP ghost and chiral spin trace 16. Keep the regulator through the sector sum. For signed fundamental indices define

$$X_p(i,j)=E_{ij}+p\,{\rm sgn}(ij)E_{-j,-i},\quad H_p(i)=E_{ii}+pE_{-i,-i}.$$

Take $p=-1$ for gauge, ghost and two DD components, $p=+1$ for four ND components. The fermion projection uses ND chirality. Short generators have norm one. DD commutators measure the charge. A relative ND commutator flips p. [Matrix test](color.py) · [Results](color.log)

* For three distinct absolute labels the bracket of $X_p(i,j),X_q(j,k)$ is $X_{-pq}(i,k)$. The independent parities and reflected orientations supply a full parent spin sum. With one probe and two spectators the masses squared are $(1+y,1+y,0)$.
* For a return to i the bracket is $H_{-pq}(i)-H_{-pq}(j)$, norm squared 2 independent of parity. This also gives a complete parent.
* For a return to $-i$ it is $(1+pq)E_{i,-i}$. Its squared norm is $1+pq$. The 1 is a parent. The remainder inserts the reflection R on the long leg, +1 on the first six components and −1 on ND. For a quartic with that leg omitted insert R on both short legs. An ND background commutator flips parity before applying this rule.

Two cubic vertices or one quartic involve at most three independent color labels after Jacobi reduction. Graphs without a spectator have no relative ND dependence. Two distinct spectators give zero by the parent integral below. For each probe–spectator pair the short roots $e_0+e_j,e_0-e_j$ close on $-2e_0$, and $e_j+e_0,e_j-e_0$ close on $-2e_j$. Include the negatives. The factor 2 on an allowed root times the half projector gives one copy per triangle orientation. For a fundamental boundary four signed short generators with fundamental trace 2 each, four flavors and division by two for the orientations in the kernel give 16 copies per spectator.

Thus the displacement-dependent part comes from $2N$ copies of $\mathcal P=T_0+T_4+8Q$, with two reflected pieces labeled by long mass squared and a fundamental piece Q. This tests leading color directly. Planar equivalence and [Dine and Seiberg](https://arxiv.org/pdf/hep-th/9705057) alone leave the soft relative insertions and subleading term undetermined. Terms constant in y need separate treatment for the absolute anomaly.

## Integrand

Here are rules to reproduce [heat.py](heat.py) without its reduced spin formulas. The ordered charges z and DD momenta in units m are $(1,-1,0)$ for $T_0$, $(1,1,-2)$ for $T_4$, and $(1,0,-1)$ for Q. In the first two cases the ND momenta are $(\sqrt y,-\sqrt y,0)$. In Q, edges 0,1 are fundamental. Edge 2 has the short mass but no ND momentum in the projected spin numerator.

Use positive dimensionless lengths $s_i$, $U=s_0s_1+s_1s_2+s_2s_0$, $w_i=bz_i s_i$, $H_i=bz_i\coth w_i$ with neutral limit $1/s_i$. The three-line measure apart from common constants is

$$d^3s\,U^{-2+\epsilon}\exp[-\sum s_i m_i^2/m^2]\,
\prod_i\frac{w_i}{\sinh w_i}\ \frac{\sum 1/s_i}{\sum H_i}.$$

The last ratio integrates the magnetic components of vertex separation. Schwinger phases cancel by charge conservation. Let $J_{12}=i,J_{21}=-i$ in the field plane and zero outside. With $[D_1,D_2]=-igzB_{\rm mag}$ the vector transport is $G_i=\exp(-2w_iJ)$. The two ends of the scalar kernel give linear factors $H_i I-bz_i J$ and its transpose. For distinct legs the left-right momentum contraction is

$$C_{ij}=-\frac{(H_i I-bz_iJ)(H_j I-bz_jJ)}{2\sum H_k}.$$

Fix diagonal blocks by vanishing row sum, including the derivative of the endpoint factor. In the $2-2\epsilon$ perpendicular directions set b to zero. In internal directions use the fixed momentum dyads. Use algebraic contractions without complex conjugation.

1. Put $V_i=G_i$ for a parent, $V_2=RG_2$ for a reflected triangle, and $V_0=V_1=(1-R)/2,V_2=(1+R)G_2/2$ for Q. Contract two copies of $\delta_{AB}(P_0-P_1)_C+\mathrm{cyclic}$ with $\otimes_i V_i$ replacing momentum products by C. Multiply by $-1/2$ from the connected second cumulant in the oriented-edge convention. For 33 add the ghost term $-\sum_{\rm cyc} C_{ij}^{AB}V_k^{AB}$.
2. In Q include the triplet scalar potential. Write $\mu^r_{\rm anti}=i\eta^r_{lm}[Y_l,Y_m]/2$ and $\mu^r_F=q^\dagger\sigma^r T^a q$ with common gauge contraction understood. Linearization in a single ND direction gives three orthogonal short fluctuations via $\eta^r_{lm}[Y_l,h_m]$. The cross vertex squared uses $\sum_r {\rm tr}(\sigma^r\sigma^r)=6$. Both charge orientations cancel the cumulant half. The extra numerator is $-6y$. Pure fundamental quartics have no y dependence and neutral massless tadpoles vanish in DRED.
3. For each cyclic choice of boson k add

$$-\tfrac12 C_{ij}^{MN}V_k^{AB}
{\rm tr}_{+}[\gamma_A\gamma_M e^{-w_i i\gamma_1\gamma_2}
\gamma_B\gamma_N e^{w_j i\gamma_1\gamma_2}].$$

The trace is chiral with the Majorana factor included. For a reflected fermion insert the ND chirality matrix. Its trace vanishes here since a single ND direction and field plane cannot saturate the required antisymmetric traces. Only the reflected boson choice survives. For Q the projector halves the trace. A single off-diagonal ND numerator cannot connect the fundamental chirality states. [tensor.py](tensor.py) evaluates the contractions with 32 by 32 matrices before expansion at four-dimensional momentum rank.

4. For each omitted leg k use two one-line measures $ds_i\,s_i^{-2+\epsilon}e^{-s_i m_i^2/m^2}w_i/\sinh w_i$ and the factor

$$\tfrac12\big[{\rm tr}(V_i){\rm tr}(V_j)-{\rm tr}(V_iV_j)-4\sinh(2w_i)\sinh(2w_j)\big].$$

Apply the omitted-long rule above. The last term contracts fields within a commutator. For generators a,b the Cartan inner product equals $\|[a,b^\dagger]\|^2-\|[a,b]\|^2$ by Jacobi. Reversing the second charge in the first part produces $\mathrm{tr}(G_iG_j^T)-\mathrm{tr}(G_iG_j)$. Dropping this spoils the parent kinetic cancellation. For Q only a short vector and fundamental scalar contribute a y-dependent seagull, giving half the product of traces.

Expand through $b^4$. The Euclidean density per copy is $g^2m^4/(16\pi^2)^2$ times the integrated result at $\epsilon=0$, suppressing a common regularization factor tending to one. The [SQED control](heat.log) uses one hyper with neutral vector, half the two-orientation Q rule and three scalar tadpole products. Its finite magnetic coefficient is −1. This agrees after continuation with [Kuzenko and McArthur, Eqs. 3.1, 5.29–5.30](https://arxiv.org/pdf/hep-th/0308136) using $e_{\rm KM}^2=2g^2$ for the real canonical scalar. Their [non-Abelian calculation](https://arxiv.org/pdf/hep-th/0310025) uses other backgrounds and groups.

## Moments and subtraction

For a term $s_0^i s_1^j s_2^k U^{-D}$ with $D=2-\epsilon+d$ including any extra denominator power, permute a massless line to slot 2. At masses squared 1,1,0 integrate that length first, then the other sum and fraction, obtaining

$$\mathrm B(k+1,D-k-1)\mathrm B(i+k+2-D,j+k+2-D)\Gamma(i+j+k+3-2D).$$

Continue meromorphically. For masses squared 1,1,4 symmetrize the two short lengths, replacing $s_0s_1=U-(s_0+s_1)s_2$. The remaining moments are negative mass derivatives of the basic sunset $I_D(A,A,C)$ with A a common squared mass. With $J_n(A)=\Gamma(n-D)A^{D-n}/\Gamma(n)$, integration by parts of $(p-q)\cdot\partial_p$ on denominators $p^2+A,q^2+A,(p-q)^2+C$, including the divergence, gives

$$\tfrac12(4A-C)\partial_A I_D-(2D-3)I_D=J_2(A)[J_1(A)-J_1(C)].$$

Use $A\partial_A+C\partial_C=2D-3$ acting on I. Differentiate n times in A **before** setting $A=1,C=4$. The highest derivative drops out, leaving divisor $2n-2D+3$. Mixed derivatives follow by differentiated homogeneity. This avoids dividing by a vanishing discriminant. See also [collinear vacuum integrals](https://arxiv.org/pdf/2210.10593). [masters.py](masters.py) checks seven convergent examples by sector quadrature at $\epsilon=.83$.

Strip $\Gamma(\epsilon)^2$, set $L=4^{-\epsilon}$ and keep exact rational functions. The parent sums vanish for both mass assignments through orders $b^0,b^2,b^4$ at $y^0,y^1$. The reflected and Q vacuum and kinetic tests vanish separately. At quartic order the origin finite terms are −24, −24 and +6. For the y derivative the simple pole residues are +16,+16,−4. Both sums vanish with weights 1,1,8. In particular it is unsafe to take a four-dimensional trace and then discard each divergent integral separately. The stripped slope is

$$-\frac{16\epsilon(\epsilon+1)(\epsilon+2)}{(\epsilon-1)(2\epsilon+3)}
[4L\epsilon^2+7L\epsilon+L-2\epsilon^2-5\epsilon-1].$$

Restoring both gamma functions gives $c_1=64(1-\ln2)/3$. [Exact output](heat.log)

**Infrared scope.** The surviving sunset with a massless line has two massive lines. The neutral line carries no probe flux. Neither magnetic nor y derivatives raise its propagator. Its small-momentum integral scales as $\int_0^\Lambda dk\, k^{1-2\epsilon}$. There is no logarithmic soft divergence from this line. Pure neutral tadpoles are scaleless. A linear stack gauge source is forbidden by the unbroken group and the Abelian two-derivative coupling is constant on this branch. These checks justify evaluating this hard 1PI kernel at constant field. They do not prove equality with the connected amplitude after general nonforward light cuts, lower-vertex iterations and external-state subtraction. The pole cancellation is a sector matching check, not a test of every infrared limit.

## From the magnetic vertex to a canonical slope

The Euclidean quartic is $-A B_{\rm mag}^4/(64\pi^2 f^4)$. The $2N$ factor and $dy/dt=\kappa$ at tree level give the vertex shift $-8(N+1)c_1 g^2/(16\pi^2)$. There is also a finite, numerically larger change of coordinates.

The short pair has vanishing two-derivative supertrace. The long vector and eight fundamental weights give opposite Maxwell logs with weight 8 and masses $2m,m$. The DRED field term is $8g^2 B_{\rm mag}^2\Gamma(\epsilon)(1-4^{-\epsilon})/(16\pi^2)$. Relative to the Maxwell half this gives

$$Z_D=Z_F=1+2g^2\ln2/\pi^2,\qquad Z_Y=1$$

through one loop. The DD kinetic equality uses the vector multiplet relation. Only the short sector sees the ND derivative and it cancels at two derivatives. As a separate normalization check [Dorey, Khoze and Mattis, Eq. 22](https://arxiv.org/pdf/hep-th/9611016) gives the same massless four-flavor threshold in rank one after using $g_{\rm SU(2)}=2g$. The scalar and photon powers in $f^4 B_0^4$ cancel under canonical conversion, while $y=\kappa t Z_D/Z_Y$. Thus $8N/(1+y)^2$ adds $-32(N+1)g^2\ln2/\pi^2$ to the slope. A finite coupling change starting at $g^3$ cannot alter the coefficient of $g^2$. A finite **relative field** redefinition can. Comparing in bare displacement coordinates would keep only the first column of the result.

Adding gives the candidate

$$\delta_N=-\frac{32(1+2\ln2)}{3\pi^2}(N+1)g^2+O(g^4).$$

At fixed g the $g^2 N$ and $g^2$ coefficients are equal. It is the $g^2N^2$ term that vanishes. At fixed $\lambda=Ng^2$ this is $O(\lambda)(1+1/N)$ against a leading slope of order N. An extra independent spectator coefficient p would yield $(N+1)[K+(N-1)p]$. The measured combination $2\delta_2-3\delta_1$ would be $6p g^2$ at this order. Two ranks alone cannot justify that polynomial.

## Exploratory extension across the mixed branch

[profile.py](profile.py) generalizes the integrals to arbitrary integer $n\ge1$. In a numerator term $y^z$ with z zero or one, multiply by $(-1)^n(-n)^z/n!$ and insert the sum of surviving short lengths to power $n-z$. For 110 this is a rising factorial by homogeneity. For Q shift the short exponent alone in the beta functions. For 114 shift the common A derivative order in the preceding recurrence. A pinched product uses the same common rescaling of surviving short masses. Define $P=(\epsilon)_n,T=(2\epsilon)_n$ as rising factorials. The stripped answer times $(-1)^n n!$ is

$$\frac{8(\epsilon+n)(\epsilon+n+1)}{(\epsilon-1)(2\epsilon+2n+1)}
\left[2P\left(L(4\epsilon^2+5\epsilon n+2\epsilon+n^2)-6\epsilon^2-8\epsilon n-3\epsilon-2n^2-n\right)+T(2\epsilon+n)(2\epsilon+n+1)\right].$$

Use $P=\epsilon(n-1)![1+\epsilon H_{n-1}+\cdots]$ and likewise for T. With $H_n$ harmonic the restored coefficient is

$$c_n=(-1)^n\frac{16n(n+1)}{2n+1}\left[2n\ln2-(n+1)H_n\right].$$

For $u=\kappa t<1$ let $C_{\rm loop}(u)=\sum_{n\ge1}c_n u^n$. The candidate contribution from the surviving sectors gives

$$A_2(t)/N=-C_{\rm loop}(u)/(2\pi^2)-32\ln2\,u/[\pi^2(1+u)^3].$$

This extension assumes the complete parent quartic vanishes along its entire ray by the maximal parent symmetry and scaling. The direct parent tests cover the origin and slope. At $u_*=2/\sqrt3-1$ the ratio makes the series rapidly convergent. Orders 48 and 64 agree within $10^{-32}$ for the kernel and its mean. The bound $|c_n|\le 48(n+1)^3$ also gives a geometric tail with the successive bounding terms in ratio below .17 after 48.

If the **full** LAW-0140 transfer holds, $B_2=(\operatorname{mean} A_2-A_2)/t$, and the zero shifts by $-g^2(A_2-B_2)(1+u_*)^3/(16\kappa)$. The [series output](profile.log) gives $+0.07630813095g^2$ for USp(4) and $+0.16061202738g^2$ for USp(6). These predictions require more than the origin anomaly. Testing them by reusing the transfer formula on the same photons would be circular.
