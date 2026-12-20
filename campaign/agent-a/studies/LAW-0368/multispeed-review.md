# Can several speeds hide the missing channels?

[Prior plan](multispeed-review-plan.md) · [Independent rational checks](multispeed-review.py) · [Output](multispeed-review.log)

I received the proposed conclusion and hypotheses, including the constant numerator, independent spherical drives, calibration, positivity and speed interval. I derived the result before receiving the parent's proof or any scores. **The exact pole claim survives. Its extension to finite precision fails without more information.**

## Derivation

Group equal speeds before applying positivity. For a pole with squared speed $w$, take the propagation axis z and $\omega=\sqrt w\,q$. Conservation sets the longitudinal current to $\sqrt w\,a$, the zz stress to $wa$ and the mixed transverse-longitudinal stresses to $\sqrt w\,j_\perp$. Decompose transverse stress into its two-dimensional trace t and traceless part H. With the question's normalization of the denominator, the on-shell numerator is

$$
 (A+2wB+w^2 C+wD+w^2 E)a^2+
 2(B+wC)at+(C+E/2)t^2+
 (D+2wE)|j_\perp|^2+E H:H .
$$

A positive semidefinite quadratic form vanishing on two linearly independent scalar drive vectors vanishes on their span. This requires actual illumination of both directions at the speed being tested. A source whose Fourier transform vanishes there provides no such test. The remaining modes have weights $V=D+2wE\ge0$ and $E\ge0$. Thus

$$
 C=-E/2,\quad B=wE/2,\quad A=w^2E/2-wV,\qquad
 \Delta=\sum(B-A)=\sum[(1-w)B+wV].
$$

These last terms are nonnegative at $0<w\le1$. If $\Delta=0$, every vector weight vanishes and each nonzero E occurs at unit speed. The aggregate coefficient vector is $(1/2,1/2,-1/2,-2,1)$. This argument also works for integrable coefficient densities over a positive measure with the same hypotheses almost everywhere. It fixes observable exchange in the assumed class. Multiplicities, other decoupled modes and nonlinear completions remain free.

## Sharp concern about precision

Even with $\Delta$ small and positive, only the **B-weight** of slow modes is directly controlled. For $0<h<1$,

$$
 \sum_{w\le1-h} B \le\Delta/h .
$$

If an independent floor $w\ge w_0>0$ holds, then

$$
 0\le \sum(E-2B)\le 2\Delta/w_0,\qquad
 0\le\sum V\le\Delta/w_0.
$$

The calibration alone gives no such floor. For a mode with squared speed s take $B_s=\delta$, plus $B_1=1/2-s\delta$ at unit speed. Set both V to zero and use the silent relations above. Then $A_{\rm total}=1/2$ and $B_{\rm total}=1/2+\delta(1-s)$ yet $E_{\rm total}=1+2\delta(1/s-s)$. At $\delta=10^{-6}$ and $s=10^{-9}$, the relative static light discrepancy is smaller than two parts per million while E exceeds 2000. The normalized static exchange between orthogonal transverse unit null beams, $A+2B+C$, is about −999 versus +1 in GR. This is a synthetic sensitivity test. A slow branch requires a long preparation to attain its static response. Radiation from fast matter and limits on dynamical instabilities would need independent investigation. The example concerns residues and does not establish viable gravitating matter.

## Relaxing one exact hypothesis

* **Upper speed.** Take $w=(1/2,2)$ and $B=(1/3,1/6)$ with V zero. Both calibrations are exact, every spherical drive is silent and all radiation weights are nonnegative. The static beam exchange at a right angle becomes 3/4. The second pole outruns the stipulated light cone.
* **Constant numerator.** Keep GR and add a canonical axial vector field X with free density $(|\dot X|^2/w-|\nabla X|^2)/2$ and coupling $gX\cdot(\nabla\times j)$ in the preferred frame. It contributes $g^2(q^2|j|^2-|\mathbf q\cdot j|^2)$ over the same type of retarded denominator at speed $\sqrt w$. This parity-even polynomial vanishes on spherical currents and static dust. Its radiative weight is positive for transverse currents. At $q=2$, $w=1/4$ and $g=1$ the unit transverse response numerator is 4. It leaves the leading long-distance residue untouched, since the numerator has two extra powers of wave number. This local driven-field example introduces a new scale and no interacting dynamical matter completion.

The strongest experimental discriminator against the precision loophole is an independent shear measurement. The exact equality of two calibration constants should remain a hypothesis whenever these are measured with finite errors.
