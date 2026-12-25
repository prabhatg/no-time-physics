# Independent audit of same-address contact

The reviewer received the isometric contact rule, isotropic target and proposed partial transpose test. No target measurements or scoring implementation were used. [Independent checks](mathcheck.py) · [Output](mathcheck.log). The proofs below are analytical. The numerical checks reproduce specific frames, ranks, and trace bounds to absolute tolerance $10^{-11}$.

Write $S$ for the projector onto symmetric pairs of complex triplets, $W=\sum_i |ii\rangle/\sqrt3$ in Cartesian axes and $P=|W\rangle\langle W|$. The target generator is $B=bS+dP$. The rival is $C=\sum_i g_i |v_i v_i\rangle\langle v_i v_i|$ with $\sum_i |v_i\rangle\langle v_i|=I$. All couplings are real. Compression applies to a generator. It need not commute with exponentiation in an enlarged space. The tests below assume projected dynamics without excursions into other modes.

## A calibration-independent price

**At three addresses** the $v_i$ are an orthonormal basis. Put $p_i=|\langle v_i v_i|W\rangle|^2\le1/3$ and $p=\sum_i p_i$. There is a state $W'$ orthogonal to $W$ with the same three probabilities. Multiply the diagonal amplitudes by the three cube roots of unity $\zeta^i$. In their three-dimensional orthogonal complement give $W'$ a component of norm $\sqrt{1-p}$ canceling the residual overlap. This is possible because

$$
\left|\sum_i p_i\zeta^i\right|\le\sum_i (1/3-p_i)=1-p.
$$

Both states have equal expectations of $C$ while their target expectations differ by $d$. Hence $\|C-B\|_{\rm op}\ge|d|/2$ even allowing an arbitrary scalar offset. Equality is attained by a real Cartesian basis with $b=0$ and $g_i=d/2$. This is an error on the full operator. The unknown $W'$ depends on the rival. A single measured transition without the symmetry premise does not constitute tomography.

**With more addresses** and $d\ne0$ the exact minimum allowing a free offset is six. If $b(b+d)\ne0$, ordinary rank is six. At the two exceptional values of $b$ the partial transpose has rank nine, since its eigenvalues are $2b+d/3$, $b/2+d/3$ and $b/2-d/3$ with multiplicities 1, 5 and 3. Each transposed address contributes at most one rank. Conversely take the six unit axes $q_i$ through opposite icosahedral vertices and $v_i=q_i/\sqrt2$. The six axes are cyclic permutations of normalized $(0,1,\pm(1+\sqrt5)/2)$. Direct summation gives $\sum_i |v_i\rangle\langle v_i|=I$ and $\sum_i |v_i v_i\rangle\langle v_i v_i|=(2S+3P)/10$. Equal couplings $10d/3$ exactly realize $b=2d/3$. This agrees on every relative pair phase. An absolute energy reference can expose the scalar shift.

## A rival with only three addresses per shot

The rank test presumes one fixed generator. Instead draw a uniform real rotation $R$ independently for each preparation. Take the three columns of

$$
R\begin{pmatrix}
\cos u&i\sin u&0\\
i\sin u&\cos u&0\\
0&0&1
\end{pmatrix}
$$

as the basis. Give all addresses the same coupling $g$. Then $p=(1+2\cos^2(2u))/3$. Rotational averaging gives $gp$ on the one-dimensional singlet and $g(3-p)/5$ on the five-dimensional irreducible complement by trace. Set $g=(6b+d)/3$ and $p=(b+d)/g$ whenever $1/3\le p\le1$ and $g\ne0$. This reproduces **all first derivatives** of pair-state evolution. For example the code verifies both signs of $d/b=\pm0.1$ using finite icosahedral averaging. The rival needs an independently varying interaction basis hidden from the single-particle calibration.

With a frozen draw throughout a pulse, singlet survival is $1-4p(1-p)\sin^2(gt/2)$ against unity for the target, using angular-frequency units. Rapid basis cycling within a pulse evades this check by the product formula. It costs control or hidden dynamics. The average generator alone cannot distinguish these models.

## A sharp test for any frozen three-address mixture

Let $U=S+\sum_i(z_i-1)|v_i v_i\rangle\langle v_i v_i|$ with arbitrary unit phases. The reference gate, modulo its common phase, is $U_*=S+(e^{-i\phi}-1)P$ for $\phi=dt$. Put $h=e^{i\phi}-1$ and $r=|1+h/3|=\sqrt{1-(8/9)\sin^2(\phi/2)}$. Then

$$
|\mathrm{Tr}(U_*^\dagger U)|\le\sum_i|1+hp_i|+|3+h(1-p)|\le 3+3r .
$$

The middle expression is convex on the cube $0\le p_i\le1/3$. At corners with zero or three nonzero coordinates it equals $3+3r$. At the other two types of corners it is $2+r+\sqrt{2+7r^2}$ or $1+2r+\sqrt{5+4r^2}$. Squaring the required nonnegative inequalities reduces both to $(1-r)(3r-1)\ge0$. A real basis and $z_i=(1+\bar h/3)/r$ attain equality.

A Haar-random pure input in the six-dimensional symmetric space has mean target-output probability

$$
\bar F=\frac{6+|\mathrm{Tr}(U_*^\dagger U)|^2}{42}
\le\frac{6+9(1+r)^2}{42}.
$$

This follows by averaging the input projector squared in tensor product, giving identity plus exchange divided by 42. At $\phi=\pi$ the ceiling is **11/21**. The same ceiling holds for any mixture of frozen bases independently sampled before the probe choice. This is a test of the single-contact model, including its fixed-basis and single-pulse assumptions. It requires independent state preparation and verification, a calibrated phase, removal of other evolutions, and an accounting of leakage and missed outcomes. Arbitrary nonlocal pair terms, unresolved evolution during the pulse and extra sites remain open alternatives.

A finite preparation list suffices. With probability $1/7$ draw one of six coordinate states uniformly. Otherwise use equal magnitudes $1/\sqrt6$, first phase fixed and the other five independently uniform over the cube roots of unity. This uses 243 possible phase states. Phase averaging leaves only matched index multisets in the second tensor moment. Equal-index terms receive an extra $1/42$ from the coordinate states. The resulting moment is exactly the Haar moment, checked entrywise in the script.
