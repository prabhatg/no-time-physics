# Independent global-symmetry challenge · LAW-0406

I was given the direction note and its proposed large-weight family. I checked the assumptions against [0297](../LAW-0297/content.md), [0298 on symmetry](../LAW-0298/symmetry.md) and [0298 on matter](../LAW-0298/matter.md). The following argument uses the Pati–Salam subgroup to test the proposal independently of the quartet enumeration. No experimental charge data enter.

**Finding.** The global group and order-four phases alone do not exclude the proposed family. A claim about the *specified* hypercharges of 0297 would be different. That LAW supplied the usual table, including the neutral singlet. This review asks what follows if the continuous generator is to be recovered while retaining the nonabelian representations, interactions, global quotient and discrete transformations.

## A faithful embedding, including the center

Use the block subgroup

$$
P=(SU(4)\times SU(2)_L\times SU(2)_R)/\langle(-I_4,-I_2,-I_2)\rangle\subset Spin(10).
$$

The lift of the real 6+4 decomposition has this kernel, as reviewed in [Baez and Huerta, §3.4](https://arxiv.org/pdf/0904.1556#page=56). On a 16 it acts by $(4,2,1)\oplus(\bar 4,1,2)$. The vector contains the Higgs bidoublet $(1,2,2)$. This is a representation check. Gauging all of P or adding extra light Higgs fields is unnecessary.

For $d=6t+1$, $r=d+6$, $t\ge0$ integral, map the covering product $SU(3)\times SU(2)\times U(1)$ into P by

$$
(A,U,e^{i\theta})\longmapsto
[\operatorname{diag}(e^{ir\theta}A,e^{-3ir\theta}), U,
\operatorname{diag}(e^{3id\theta},e^{-3id\theta})].
$$

Reading off the weights gives $(r,-r-3d,-r+3d,-3r,3r+3d,3r-3d)$ on $(Q,u^c,d^c,L,e^c,N^c)$ and $3d$ on H. A Spin(10) singlet interaction is invariant under every such subgroup. Yukawas to H and its conjugate respect these weights. The maps with $r\ne d$ are physically distinct from the usual one since the nonabelian singlet now transforms under the circle.

For a kernel element, the lepton phase and right doublet require $3r\theta$ and $3d\theta$ to be integral multiples of $\pi$. Since $\gcd(r,d)=1$, $\theta=\pi k/3$. Both signs equal $(-1)^k$, so $U=(-1)^k I_2$ and $A=e^{2\pi i k/3}I_3$. All these elements are in the kernel. This gives precisely the conventional diagonal quotient $G_6$.

Put $z=[iI_4,I_2,-I_2]$. It acts by i on every component of the 16, by −1 on the vector and has square the central Spin(10) fermion sign. No nonidentity power of z is in the image. Indeed the right factor of an element equal to $z^m$ forces $\theta=\pi k/(3d)$. The lepton phase $e^{-i\pi rk/d}$ must then equal $\pm i^m$. An odd d excludes imaginary values. For a real phase $d\mid k$, and the lepton and right signs coincide. For $m=2$ they differ, even after simultaneous sign reversal. This excludes additional identifications. The ordinary embedding $r=d=1$ passes the same tests.

## Backgrounds and anomaly

There is thus a map, identity on the spacetime factor,

$$
(Spin\times_{\mathbb Z_2}\mathbb Z_4^X)\times G_6
\longrightarrow Spin\times_{\mathbb Z_2} Spin(10).
$$

Extending structure group by this map sends every background of the source group into an allowed target background. This includes gauge bundles that do not separately lift to the three covering factors. On the original fields the chiral fermion anomaly is the pullback of the 16 anomaly. The external bordism input is [Wang and Wen, pp. 6–7, Eqs. (9), (13)–(16)](https://arxiv.org/pdf/1809.11171#page=7). The possible mixed global invariant is $w_2w_3$, and the detecting Spin(3) restriction of the 16 has eight doublets, giving zero coefficient. Independently, on the oriented Spin–ℤ₄ backgrounds specified by 0298, $w_2(TM)=a^2$ implies $w_3(TM)=Sq^1(a^2)=0$ by the Cartan formula. This reasoning concerns the ordinary chiral matter anomaly, without an additional invertible phase. It gives no dynamical lattice gap or required ultraviolet symmetry-breaking vacuum. A connection extends by the subgroup map. A Higgs expectation in a flat vacuum need not define an everywhere nonzero Higgs section on every bundle.

## The strongest objection is a choice of normalization

Write $b=3(B-L)$ and $y=6Y_{\rm old}$. The integer weights $w=dy+6b$ satisfy $w\equiv y\pmod 6$. Consequently $(5b-2w)/3$ agrees with the old $X=(5b-2y)/3$ modulo four. Composing z with a circle transformation of angle $\pi/3$ reproduces $\exp[i\pi 5(B-L)/2]$ on the fields and leaves the Higgs invariant. This composite may differ on colored fields from an order-four representative by a gauge transformation. Equivalently compose z with the weak center to leave the Higgs invariant and retain an exact order-four representative.

Demanding instead that the *electroweak-normalized* $Y_{\rm phys}=w/(6d)$ satisfy $5(B-L)-4Y_{\rm phys}\equiv X\pmod4$ imposes another condition. The shift on Q is $-2(r-d)/(3d)$. It vanishes modulo four only if $r=d\pmod{6d}$, which forces $d=1$ for primitive weights. Even this stronger congruence allows $r=7,d=1$. Imposing literal equality as real numbers with fixed X and B−L forces $r=d$ directly. This last possibility is an input identification of the generator. A required unified breaking sector, specified line spectrum or independently enforced restriction on the integer embedding would need separate analysis. The audited discrete and bundle assumptions alone do not select it.
