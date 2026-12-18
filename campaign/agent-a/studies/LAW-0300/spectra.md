# Which spectrum can isolate the mirror?

**Analytical follow-up to the independent review.** Use the [finite slab](cylinder.md) in the original hopping units. All statements here concern the ungauged system with its A(0) factor removed. The central obstruction is kinematic. Even restricting to a singlet at zero momentum can leave gapless composites of the desired target.

## The combined gap must close

Take $q=2\pi/L$ along one axis of an increasing periodic box. Let a annihilate a normalized A₁ spin eigenmode at q with eigenvalue $s=\sin q$, $t=1-\cos q$. Its commutator with the Hamiltonian involves just s times itself and t times the corresponding B₁ mode b, up to overall sign. Add the energy second moments of $a\Omega$ and $a^\dagger\Omega$ on the interacting ground state. The anticommutators give $s^2+t^2$, while their squared norms sum to one. Both vectors are orthogonal to the unique ground state by parity. Thus
$$0<\Delta_{\rm all}\le 2\sin(\pi/L).$$
This holds at arbitrary finite positive coupling and depth for the original cap. The upper bound holds whenever the ground is simple with definite parity and the A commutator is unchanged. It precludes a positive uniform gap for this observable. It does not assign the volume exponent −15 to the mirror.

For a neutral singlet take $O=\sum_f u_f^\dagger w_f$ at the same q, using the positive and negative helicities of A₁ and all 16 flavors. Wrong occupations have expectation at most $(t/s)^2$ from the ground energy inequality applied to $u_f$ and $w_f^\dagger$. The norm squared of $(O-\langle O\rangle)\Omega$ is at least the commutator expectation $16[1-2(t/s)^2]$. Projecting $[H,O]-2sO$ off the ground gives residual norm at most $32t$ by the triangle inequality. Thus the zero-momentum neutral singlet gap is at most $2s+8t/\sqrt{1-2(t/s)^2}$ when the denominator is real and positive.

Even imposing odd particle-hole character need not help. Use the unitary transformation C sending A to $i\sigma_y A^\dagger$ and B to its negative at the same momentum (includes spatial inversion). Transposition reverses the spin term after conjugation, the real Wilson hopping is preserved and 32 reversals have even reordering parity. For $p=\pm q$ form $O'=\prod_p\sum_f u^\dagger_{p,f}w_{2p,f}$. The difference $F=O'-CO'C^{-1}$ is odd since C squares to parity on the fields. It is a neutral singlet of zero momentum. Let P select correct occupations at all four momenta. For sufficiently large L,
$$\|P\Omega\|^2\ge1-64(\tan^2(q/2)+\tan^2 q).$$
Project the output onto one positive particle at each ±q and one negative hole at each ±2q with no further defects there. Only $O'P\Omega$ contributes. Its norm is $16\|P\Omega\|$ by orthogonality of flavor strings. Expanding the commutator by the product rule therefore bounds this gap by
$$2(\sin q+\sin 2q)+64[t(q)+t(2q)]/\|P\Omega\|,$$
which also vanishes. The small-box odd occupation line in [the level comparison](boxes.md) needs a matrix-element test in larger boxes.

## A spectral weight diagnostic

Use normalized addition and removal measures A and B of the two linked modes at signed frequencies ω. At fixed momentum and helicity the exact matrix-element equation implies
$$(\omega-s)^2\,dA=t^2\,dB.$$
At depth one b is itself the cap mode. At greater depth it is B₁, so a transfer to the last layer needs further equations. For any window outside $|\omega-s|<r$, A weight is at most $t^2/r^2$. More decisively at a nonzero Wilson corner $s=0$, $t>0$, a unique ground implies
$$\int \omega^{-2}dB=1/t^2.$$
No finite-size B spectral threshold can exceed t there. If the thermodynamic B spectra appear to move above t, check for lost inverse moment at zero. For instance take t=1 and put A at $\epsilon$ and 2 with weights $3/(4-\epsilon^2)$ and its complement. B has weights obtained by multiplication by $\omega^2$. Its low mass vanishes as $\epsilon^2$ while A keeps 3/4 in the limit. A quadratic four-mode bath realizes the absolute-frequency example. Include both signs with half weights, take the diagonal energy matrix, choose a from the square roots of the weights, and take b proportional to that matrix applied to a. These are orthogonal and obey the required first row.

A robust test measures the inverse moment from **below** a sliding cutoff at every wrong corner. It equals the unwanted A low-frequency weight divided by $t^2$. This tests decoupling without assuming a single pole. It is a global fermion test. A [physical string probe](gauge.md) is a distinct measurement under local Gauss projection.
