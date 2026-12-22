# Independent adversarial audit of LAW-0409

I read the frozen specification and LAW-0408 scales, without using the author's scripts. The earlier aligned-seesaw test with the smallest Dirac mass on the electron row does not apply here.

## Projection bound

Let $P=\mathrm{diag}(0,1,1)$, $p=|U_{e3}|^2$, $q=|U_{e2}|^2$ and $m=U^*\mathrm{diag}(m_i)U^\dagger$. For $m_3\ge m_2$,
$X=p(1-p)(m_3^2-m_2^2)\le (1-p)m_3^2$.
For $m_3<m_2$, $X\le p m_2^2\le (1-q)m_2^2$ by row unitarity. In either ordering
$$X\le\sum_i(1-|U_{ei}|^2)m_i^2=\Vert mP\Vert_F^2
\le (F/M_I)^2\Vert D\Vert_2^2\Vert DP\Vert_F^2.$$
The last step uses the spectral norm of $M_I M_R^{-1}$ bounded by one, so splitting upward, complex phases and arbitrary right orientation cannot help. Diagonal running factors of 1.01 on both sides multiply the final upper bound by at most $1.01^4$. This proof even survives ambiguous closest-pair assignments. It requires exact left alignment and a unitary three-state low-energy theory.

For $\lambda=1$, $2\le10^6y_e\le4$, $5\le10^4y_\mu\le7$, $y_\tau\ge.008$, and $M_I\ge3\times10^7$ GeV, the rational script gives $X\le3.357\times10^{-5}$ eV², below the rectangle floor $3.958365\times10^{-5}$ eV². At $1.39\times10^8$ GeV the same loose box gives $1.564\times10^{-6}$ eV². This is a sufficient box check. Confirm that the actual interpolation envelopes lie in the box before applying it.

## Explicit rival

Reuse the same charged matrices. In a common down and lepton basis set $Y_d,Y_e$ diagonal and $Y_u=V_{\rm CKM}^T\mathrm{diag}(y_u,y_c,y_t)V_{\rm CKM}$ in left Takagi convention. Any accepted charged solution gives identically the same charged score after changing only the neutral vertex normalization and heavy orientation. The frozen EFT permits this. These effective vertices leave their UV completion open.

Write $a=174.1\,y_\mu$ GeV, $r=y_e/y_\mu$, $s=\sqrt{1-4r^2}$. Take $VV^T$ with a two-by-two block $\left(\begin{smallmatrix}2r&s\\s&-2r\end{smallmatrix}\right)$ and third entry one. This real symmetric reflection is realized by taking a square root with eigenvalues $1,i,1$. With $T=F\lambda^2 a^2 r/M_I$ converted to eV, the first block of $-m/T$ is $\left(\begin{smallmatrix}2&s\\s&-2r^2\end{smallmatrix}\right)$. Define $B=1-r^2$ and $A=\sqrt{1+B^2}$. The masses in units of $T$ are $r(y_\mu/y_\tau)^2,A-B,A+B$ in increasing order. For $r<.01$ the lower pair is closest, and the isolated state has $p=[1+(1+r^2)/A]/2$. Thus
$$X=T^2s^2B/A,\qquad
\lambda=[X_{\rm data} A/(T(1)^2s^2 B)]^{1/4}.$$
For $F=1$ and $3\times10^7\le M_I/{\rm GeV}\le2\times10^{10}$ the root lies strictly within the frozen rival prior by rational bracketing. Nearby orientations have nonzero Haar measure. This is a support witness only. Its large electron fraction gives the wrong small-angle branch, which highlights the information lost in scoring only $X$. It neither supplies an evidence ratio nor validates a full oscillation fit.
