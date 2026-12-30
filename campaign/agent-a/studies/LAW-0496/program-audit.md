# Independent audit · How much information must the source provide?

I received the [gate](gate.md) without the lead calculations. The asymmetric and heralded extensions are exploratory. [Checks](programcheck.py) use only Python's standard library.

## One fixed interferometer admits a classical phase simulation

Include every source, ancillary register, control, loss mode and recoil degree needed to purify the arm dynamics. Assume path-preserving unitaries and a common input ensemble independent of the path. Put $W=U_0^\dagger U_1$. Its spectral projections give outcomes z of unit modulus, with probabilities p depending on the initial state. Then $C=E_p z$ exactly. A contraction from a fixed isometric dilation can be treated the same way in the larger space. All measurements of the probe alone at different analyzer phases are reproduced by one classical phase draw for each launch. This holds simultaneously for every input state with the same W. It does not guarantee the same recoil or source recovery after a coherent intervention. Implementing the classical rival from a quantum input needs the corresponding spectral measurement, or a preparation that already supplies its probabilities.

For a pure total input the optimal trace distance of the two conditional environmental states is $\sqrt{1-|C|^2}$. A selected subsystem can have far less information. With a maximally mixed qubit and $W=Z$, the source marginals agree yet C vanishes. With a source in a known eigenstate of W, a nonzero phase without entanglement is allowed. Distinct eigenphases require orthogonal program states. If the unknown enters the Hamiltonian, a timed external drive or an uncounted prior copy, the program bounds below do not apply to the smaller register.

Let $p_+,p_-$ be the spectral outcome laws and f the root fidelity of the two complete inputs. Measurement implies $B=\sum\sqrt{p_+p_-}\ge f$. Take $p=(p_++p_-)/2$, $h=(p_+-p_-)/(2p)$ on its support. Then $E h=0$ and $B=E\sqrt{1-h^2}$. With $M=(C_++C_-)/2$ and $D=(C_+-C_-)/2$, Cauchy gives

$$
|D|^2=|E[h(z-M)]|^2\le (1-|M|^2)(1-B^2)\le (1-|M|^2)(1-f^2).
$$

For a smooth one-parameter family, use the classical likelihood score instead of h. Its variance is bounded by the quantum Fisher information, yielding $|C'|^2\le F_Q(1-|C|^2)$ at regular points. In particular $|C|^2(\partial\arg C)^2$ is bounded the same way where $C\ne0$. A qubit with amplitudes $(\cos a,\sin a)$, parameter a, and $W=\operatorname{diag}(e^{it},e^{-it})$ saturates the derivative inequality with $F_Q=4$. At $a=\pi/4$ the derivative is purely phase for $\cos t\ne0$. Even a classical bit with these two probabilities and phases saturates the same relation. The QFI result alone cannot certify quantum processing. At finite support boundaries take a justified limit.

## Stronger exact test for unequal visibilities

For distinct $C_+,C_-$ rotate their common chord to height y in the unit disk. Its endpoints are $\pm d+iy$, $d=\sqrt{1-y^2}$. With $x_i=\Re C_i$ after rotation, put $l_i=(1+x_i/d)/2$. The largest compatible program root fidelity over arbitrary sources is exactly

$$
f_* = \sqrt{l_+l_-}+\sqrt{(1-l_+)(1-l_-)}.
$$

For sufficiency, use the endpoints as the two phases and square roots of the corresponding probabilities as state amplitudes. To decrease the fidelity, append partially distinguishable labels which W ignores. This construction chooses source states. A prescribed mixed pair with the same f need not realize every point in the region.

For necessity assume both l values interior. Choose positive affine functions A and B of the coordinate X on the chord, taking endpoint values $\sqrt{p_-/p_+}$ and their reciprocals for the two endpoint laws. They have the form $A=a(1+sX)$, $B=b(1-sX)$ with $ab(1-s^2d^2)=1$. Extend each parenthesis to the disk by adding $-s^2 y(Y-y)$ for vertical coordinate Y. The extended product is at least one, since $X^2\le1-Y^2$ gives

$$
AB\ge 1+ab(s^2+s^4 y^2)(Y-y)^2.
$$

Both factors stay positive by continuity. Therefore $2\sqrt{p_+p_-}\le A p_+ + B p_-$ outcome by outcome. Summation depends only on the two means by affinity. For the endpoint laws equality holds, proving the maximum. Boundary cases follow by mixing both laws with the same small amount of endpoint noise and taking a limit. Coincident means allow $f=1$. For symmetric means the chord proof reproduces the ellipse exactly. [Numerics](programcheck.log) check 21,216 three-phase cases and 1,134 attainable chords.

## Perfect on selected trials

Suppose a path-preserving instrument heralds a perfect phase gate with the same success probability p for both programs on either arm. The two requested phases differ by principal separation $0\le\Delta\le\pi$. The successful environment must be path independent for each program. Failure states can carry arbitrary information. For pure inputs with real overlap f, set $c=\cos(\Delta/2)$, $s=\sin(\Delta/2)$. Optimizing over the program overlap on success gives

$$
p_{\max}=
\begin{cases}
1-fs & 1-fs\ge fc,\\
(1-f^2)/[2(1-fc)] & 1-fs< fc .
\end{cases}
$$

To prove this, preserve the input Gram matrix in each path block. If g is the common complex success-environment overlap after a symmetric choice of phases, the two required failure overlaps have numerators $f-pg e^{\pm i\Delta/2}$ and denominator $1-p$. Both magnitudes must be at most one. Complex conjugation and convexity allow real g. The optimum is $pg=\min(p,fc)$. Squaring the residual inequalities gives the two cases. Conversely construct those failure states separately for each path. Their two Gram matrices suffice to extend the maps to controlled isometries. For $p=1$ both residuals must vanish. This construction does not impose momentum conservation, locality or recovery of the original source.

For $f=.8$ and $\Delta=\pi/2$, the optimum is .414446 versus .2 by unambiguous classical discrimination of the two pure states. The successful programs become identical, so the original state is not preserved. A high-contrast selected fringe does not tell us whether this price was paid. One needs heralding per injected program and path, output tomography, an independently justified input overlap and a separate source-recovery test. With an uncounted preparation label even a classical controller can apply the correct phase every time.
