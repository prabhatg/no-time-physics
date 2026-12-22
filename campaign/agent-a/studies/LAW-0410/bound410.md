# LAW-0410 independent analytic attack

I received the proposed two-matrix equations and the suspicion about the light-block gap. I did not read the primary calculation, run the RG or fit data. This is a necessary-condition test for three complex families at a common scale.

## A quark constraint

Let $U=H+rA,\ D=rH+A,\ H^T=H,\ A^T=-A$, with $0\le r<1$. Write $u\le c\le t$ and $d\le s\le b$ for their singular values. Let $q$ be the sine of the angle between the top and bottom left singular vectors. Define
$$h=\sqrt{s^2+(b^2-s^2)q^2},\qquad
z=\min\{1,[(1+r^2)h+2rc]/[b(1-r^2)]\}.$$
For positive $t,b$ the observables must satisfy
$$\boxed{s\sqrt{1-q^2}\sqrt{1-z^2}-d\ \le\ r(c+u)+bqz.}$$
One may substitute $r_{\max}=\sqrt{(b^2+s^2+d^2)/(t^2+c^2+u^2)}$ throughout when it is below one. Indeed $\Vert D\Vert_F^2-r^2\Vert U\Vert_F^2=(1-r^4)\Vert A\Vert_F^2\ge0$ by symmetric-skew orthogonality and the relaxed inequality is monotone in $r$.

Use a common unitary congruence to put the top left vector at $e_3$. This preserves the transpose conditions, spectra and left overlaps. Write $P$ for the two-row selector of coordinates 1 and 2. The singular values of $PU$ are $c,u$, and $\Vert PD\Vert_2\le h$ by maximizing the bottom contribution to $w^\dagger DD^\dagger w$ over unit vectors in the light plane. The right bottom singular vector has light length $\theta$ satisfying
$$b\theta\le\Vert PD^T\Vert_2\le[(1+r^2)h+2rc]/(1-r^2),$$
since $(1-r^2)D^T=2rU-(1+r^2)D$. Thus $\theta\le z$.

Remove the rank-one bottom term $B$ from $D$ and compress. The matrix $X=P(D-B)P^T$ has the form $L\,\mathrm{diag}(s,d)\,R^\dagger$. The singular values of $L,R$ are respectively $(1,\sqrt{1-q^2})$ and $(1,\sqrt{1-\theta^2})$, since the projected plane projector is the identity minus one projected unit-vector outer product. Hence the largest singular value of $X$ is at least $s\sqrt{1-q^2}\sqrt{1-\theta^2}$ and the smallest at most $d$, by the inverse-norm inequality and contraction respectively. The singular-value gap of $PAP^T$ vanishes because it is two-dimensional and skew. Their nuclear distance is bounded by
$$\Vert X-PAP^T\Vert_*\le r\Vert PHP^T\Vert_*+\Vert PBP^T\Vert_*
 \le r(c+u)+bq\theta.$$
Here $H=(U+U^T)/2$, transposition preserves singular values, projection is contractive and the compressed bottom term has rank at most one. Combining bounds gives the displayed condition.

For completeness the two-by-two gap is 1-Lipschitz in nuclear distance. Write $J(X)=\mathrm{adj}(X)^\dagger$. For $|w|=1$, $\Vert X-wJ(X)\Vert_F^2/2=\Vert X\Vert_F^2-2\mathrm{Re}(w\overline{\det X})$. The extrema of the unsquared norm divided by $\sqrt2$ are the singular gap and sum. Use the triangle inequality with $w$ minimizing the second matrix to obtain the claimed bound.

## Attacks and surviving ambiguity

- The coefficient of $r(c+u)$ is sharp at $q=0$. Choose $H=\mathrm{diag}(h_0,-h_0,t)$ and only $A_{12}=a=-A_{21}$ nonzero, real positive with $h_0>ra$, $a>rh_0$ and sufficiently large $t$. Then $c,u=h_0\pm ra$ and $s,d=a\pm rh_0$, giving equality. The exact script verifies one case.
- Even all six masses and all CKM magnitudes leave a phase rival. Simultaneously conjugating $H,A$ preserves every supplied datum and reverses the CP-odd determinant of the commutator of $UU^\dagger,DD^\dagger$. The script exhibits a nonzero rational multiple of $i$. A signed CP measurement separates this pair. It cannot evade the mass-gap inequality.
- With an independent down-sector symmetric correction, take $U=\mathrm{diag}(u,c,t)$ and $D=W\mathrm{diag}(d,s,b)W^T$ for any unitary $W$ giving the observed mixing. Set $A=0,H=U$ and add $D-rH$ to the second equation. This saturated rival spends an extra tensor. The exclusion targets the common matching law.

## Correction to the no-mixing statement in #871

Equal heavy singular values permit a symmetric unitary $C=M M_R^{-1}$. In the charged basis choose the upper block of $C$ to be the reflection with diagonal $3/5,-3/5$ and off-diagonal $4/5$, with last entry one. For aligned diagonal Dirac entries $a,b,c$, suppressing common factors, $m=D C D$ gives $(m m^\dagger)_{12}=12ab(a^2-b^2)/25$. This forces mixing whenever $a,b$ are distinct and positive. Rotating the singlets to Takagi form transfers the orientation to the Dirac columns. Equal positive masses leave only real orthogonal transformations in that basis. Setting $C=I$ in the aligned basis is an additional restriction. This correction leaves an independent upper bound on the amplitude possible.
