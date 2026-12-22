# Independent attack · What controls the two small masses?

I received the proposed rank flow, the 0411 study and its error box, then the 0412 freeze including the two-vertex rule. I used no new charged fit, likelihood, or spectrum implementation from the primary analysis. [math412.py](math412.py) checks the quantitative consequences with rational bounds and exact symbolic controls. [Output](math412.log). The matrix proofs below are analytic. This analysis grants the crossed equation and does not validate the field theory coefficient.

## 1. A necessary volume in mass space

Use GeV for the canonical type-I matrix with zero left block. Let $d_1\ge d_2\ge d_3$ be the singular values of $D$, $r_1\ge r_2\ge r_3$ those of $R$, and $m_i$ the six Takagi masses in descending order. Swapping block columns gives $|\det\mathcal M|=(d_1d_2d_3)^2$. Add the Dirac off-diagonal blocks to the matrix with only R. Singular-value perturbation gives $m_i\le r_i+d_1$ for $i=1,2,3$. Consequently

$$m_4+m_5+m_6\ \ge\ 3\left[\frac{(d_1d_2d_3)^2}{(r_1+d_1)(r_2+d_1)(r_3+d_1)}\right]^{1/3}.$$

This exact relation works even when R has no inverse and when the states have unsuitable weak content. For all scalar checks use the weakened 0411 charged limits $96<d_1<117$, $d_2>.229$, $d_3>34.82\times10^{-6}$, simultaneously. There is no assumption that any charged fit saturates them.

An independent stronger criterion for an individual ceiling $h<d_3$ uses $G=D^\dagger D-h^2 I>0$. The upper block of $\mathcal M^\dagger\mathcal M-h^2I$ is positive definite. Its lower Schur complement is

$$G-h^2R^\dagger(G^T)^{-1}R.$$

Thus three masses at or below h are equivalent to this expression being negative semidefinite. A necessary condition is $r_1r_2r_3\ge\prod_i(d_i^2-h^2)/h^3$. This follows directly from inertia and determinant monotonicity, without a seesaw expansion.

## 2. A moving pair of vertices can fill two directions at once

Write the hypothesized flow in downward log length t as

$$\dot R=C^T R+RC-\lambda\,\mathcal T(R),\quad
\mathcal T(R)=\sum_{a,b=1}^2 P_{ab}^T R P_{ba},\quad
P_{ab}=Y_a^\dagger Y_b,\qquad \lambda=4/(16\pi^2)^2.$$

Allow complex time-dependent vertices, with $W=\sum_a\|Y_a\|^2$, and any congruence generator C, including a scale-dependent scalar normalization. Norms without subscripts are spectral. Write $\mu_+,\mu_-$ for the extreme eigenvalues of the Hermitian part of C. Let $z=\int\lambda W^2dt$, $F=\exp[2\int(\mu_+-\mu_-)dt]$. For rank-one nonzero initial R the following bound is independent of the time ordering,

$$\rho=\frac{r_2+r_3}{r_1}\le\frac F4(e^{2z}-1).$$

It suffices that the right side stays below one, as here. The factor one quarter matters in the combined stress test.

**Proof.** The product inequality gives $\|\mathcal T(X)\|\le W^2\|X\|$ and $\|\mathcal T(X)\|_*\le W^2\|X\|_*$ for nuclear norm as well. Work in an instantaneous Takagi basis $R=\operatorname{diag}(r_1,r_2,r_3)$ by a unitary congruence, rotating the right legs of the vertices consistently. Use $v=e_1$, $Q=I-vv^\dagger$, $A=\sum Y_aY_a^\dagger$ and $U=\sum Y_avv^\dagger Y_a^\dagger$. Projecting the leading rank-one source to both trailing directions gives

$$\begin{aligned}
\|Q\mathcal T(vv^T) Q\|_*
&\le\sum_{a,b}\|QP_{ba}v\|\,\|QP_{ab}v\|\\
&\le\sum_{a,b}\|QP_{ab}v\|^2
=\operatorname{tr}(AU-U^2)\le W^2/2.
\end{aligned}$$

Indeed $A\preceq WI$, U is positive of rank at most two and each eigenvalue u contributes at most $Wu-u^2\le W^2/4$. This rank count uses two vertices. It does not extend with the same factor to an arbitrary number.

Set $T=r_2+r_3$. While the leading direction is simple the first diagonal gives $r_1'\ge(2\mu_- -\lambda W^2)r_1$. Also

$$T'\le 2\mu_+ T+\lambda W^2(r_1/2+T).$$

For clarity, T is the minimum nuclear norm error of a rank-one approximation. At an increment dt, fit the new first row and column by their outer product divided by the first diagonal. Its induced trailing block is second order. The residual there evolves to first order by congruence with $I+C_{22}dt$ where the subscript means the trailing two-by-two block. This costs at most $1+2\mu_+dt+o(dt)$ in nuclear norm. The leading crossed contribution has the half bound above and the trailing one has the ordinary nuclear bound. This is an upper right derivative argument and also covers zero or repeated trailing singular values. Integrating

$$\rho'\le [2(\mu_+-\mu_-)+2\lambda W^2]\rho+\lambda W^2/2$$

from zero gives the displayed estimate. A first crossing of one is impossible under its stated hypothesis. The argument permits piecewise smooth coefficients and either sign of the crossed term.

**Application.** Use $W\le1$, $F\le3$, $L\le\log(5.2\times10^9)$ for the log span and optionally two more units. Put $M$ equal to the frozen upper bound on the final $r_1$. AM–GM bounds the heavy product by $(M+117)(M\rho/2+117)^2$. Machin's identity and the exponential series give the rational enclosures in the script.

|Upper normalization M|Extra log units|Certified lower bound on light sum|
|---|---:|---:|
|$2.6\times10^9$ GeV|0|.497 eV|
|Same|2|.470 eV|
|$3.545\times2.6\times10^9$ GeV|0|.140 eV|
|Same|2|.1325 eV|

This exceeds the doubled .1284 eV screen in the combined stress. It does not prove exclusion at 1 eV per state throughout the enlarged rotating class. The charged floor and the norm envelope are inputs, not predictions of running.

## 3. Fixed-vertex test with a loose individual mass screen

At fixed vertices and $C=0$ before final normalization, set $a=.671^2$, $b=.0153^2$, $s=\lambda L$ and $z=s(a+b)^2$. The 0411 charged box gives $\|H\|^2\le a$ and $\|Y_2\|^2\le b$ from $K=(B-E)/4$, $\|B\|\le .01001$, $\|E\|\le .010334$, $\|U\|\le .6697$ and $x\le .022$, including the common square-root normalization. Dropping all but the 11 term in the first-order correction leaves the rank-at-most-two approximant $R_0-sP_{11}^T R_0P_{11}$. The discarded terms cost at most $s(2ab+b^2)\|R_0\|$ at first order and $(e^z-1-z)\|R_0\|$ beyond. The inverse exponential map gives $\|R_0\|\le e^z r_1$. Hence

$$r_3/r_1\le e^z[s(2ab+b^2)+e^z-1-z],\qquad r_2/r_1\le (e^{2z}-1)/4.$$

For the full fixed crossed exponential with both stress changes, $r_2<3658971$ GeV and $r_3<10508$ GeV. The volume bound then forces $m_4>1.178$ eV. These ceilings pertain to the stated resummation only. An uncalculated higher-loop term or changed vertex history is not bounded by a Taylor remainder for this map.

## 4. Discriminating controls

**Two simultaneous directions.** Let C now denote the real cyclic shift sending the first basis vector to the second and the second to the third. Take vertices $I/\sqrt2,C/\sqrt2$, no congruence and $R_0=E_{11}$. Then $\mathcal T(R)=(2R+CRC+C^TRC^T)/4$. With $q=e^{-s/4}$, the exact solution is

$$R(s)=\tfrac13(q^4+2q)E_{11}+\tfrac13(q^4-q)(E_{23}+E_{32}).$$

Both small singular values start at $s/4$. This attains the factor one half in the projected source. Replacing C by I retains individual singular spectra yet gives rank one. The individual spectra cannot calibrate relative orientation.

**Same endpoints, different paths.** A single active vertex suffices if its directions rotate. Hold $P=e_1e_1^T$ at both endpoints and take $R_0=E_{11}$. The static evolution stays rank one. Alternatively use two equally long interior slabs with $P_i=(e_1+e_i)(e_1+e_i)^T/2$, $i=2,3$ successively. The vertex may be taken as P itself. Each changes R by $-hP_i^T R P_i$ with $h=1-e^{-s/2}$. Direct calculation gives $\det R=h^2(1-h/4)/16$. The endpoint calibration, instantaneous singular spectra and norm budget are identical. Interior rotations are physical relative changes, not common field redefinitions. Narrow smooth ramps approximate the jumps. This is a counterexample to inferring the rank from static propagation alone, not an admissible new charged fit. It would require additional dynamics to derive this path.

**One fixed vertex.** A static Hermitian $P=Y^\dagger Y$ with ordered eigenvalues $0\le a\le b\le c$ gives a more restrictive determinant. In its eigenbasis let $R_0=r_0 uu^T$, $\|u\|=1$, no congruence. Then $R_{ij}=r_0u_i u_j\exp(-s p_i p_j)$. Put $V=(b-a)(c-a)(c-b)$. Factoring the first column exponential from each row, differencing adjacent rows and integrating each difference, then repeating for the resulting two-by-two determinant gives

$$\det[\exp(-s p_i p_j)]=(-s)^3 V
\int_a^b du'\int_b^c dv'\int_{u'}^{v'}dw\,
\exp[-s\{a(a+b+c)+(b-a)(u'+v')+(c-b)w\}].$$

The integration volume is $V/2$ and the exponent coefficient lies between $2ac+b^2$ and $a^2+b^2+c^2$. Thus $|\det R|$ lies between $r_0^3|u_1u_2u_3|^2s^3V^2/2$ times $e^{-s(a^2+b^2+c^2)}$ and the same prefactor times $e^{-s(2ac+b^2)}$. Full rank in the exponential for distinct eigenvalues and nonzero overlaps is compatible with a very small third mass. This fixed single-vertex result cannot replace the two-vertex or moving proof.

**Linear control.** For the finite matrix $R_0-s\mathcal T(R_0)$ its largest singular value is at least $(1-z)\|R_0\|$. The initial rank-one approximation and the rank-two approximation retaining the 11 term respectively bound $r_2/r_1\le z/(1-z)$ and $r_3/r_1\le s(2ab+b^2)/(1-z)$ in the notation of section 3. The bounds also hold if both legs of the correction are projected to the null subspace, since projection contracts the norm and cannot increase rank. Thus $m_4>1.040$ eV with both stress changes in either finite linear control. This is not a higher-loop uncertainty estimate.
