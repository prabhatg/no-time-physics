# A finite-g countertest with 2⁶⁴ Fock states

**Result.** In the smallest spatial quotient and at a nonzero corner, the projected zero becomes two distinct low scales. At $g/t=1000$ the first charged transition costs about $7.75\times10^{-8}t$, and the lowest neutral transition costs only $2.65\times10^{-58}t$. Both have sizable spectral weights in the surviving A orbitals. A calculation using ordinary floating point could mistake the neutral level for an exact degeneracy.

[Forecast](island-plan.md) · [Rational verification](island.py) · [Replay](island.log)

## Specify the actual box

Take one slab layer and one spatial cell with independent periodic or antiperiodic fermion boundary signs. The on-site determinant is even under every such twist. The sole momentum has components 0 or π. At a nonzero corner $h=0$ and $t=2,4,6$ for one, two or three π entries in the supplied hopping units. With M = 32 spin and internal components, the Hamiltonian on this box is

$$
H=t\sum_{i=1}^M(a_i^\dagger b_i+b_i^\dagger a_i)-g(B^\dagger+B),\qquad
B^\dagger=b_1^\dagger\cdots b_M^\dagger.
$$

The term acts whenever the B orbitals are empty or full, regardless of A occupation. Here charged and neutral refer to total occupation modulo 32. The charged probe also transforms nontrivially under Spin(10). At the untwisted origin $t=0$ exactly, so A is free. A multi-site local determinant couples momenta. **This is not a momentum-by-momentum solution on a larger box.**

## Exact reduction

Write $n_i=n_{a_i}+n_{b_i}$. Hopping swaps a and b only on a singly occupied pair. The determinant changes every $n_i$ by the same ±1 in an allowed transition.

* If there is both an empty pair and a doubly occupied pair, the determinant never acts. These hopping spectra lie in $[-Mt,Mt]$.
* For a fixed nonempty proper subset I of r singly occupied labels, with all others empty, the r active pairs give a hopping hypercube. Its all-A corner joins by one edge of modulus g to a state with r doubles and $M-r$ singles all on B. That side has an $(M-r)$-cube. Both sides have charge r modulo M.
* One exceptional neutral graph contains an M-cube with opposite corners joined to two leaves, the completely empty and completely filled states. This accounts for r = 0 and r = M together. The script checks the dimension count, including the unlinked sectors.

In pair ordering the hopping terms have no sign from intervening pairs. Single-site phases give each cube edge weight $-t$. The remaining edge signs can be chosen negative by rephasing entire components since the determinant links form bridges.

For $E=-x$ below the free bands define

$$
R_r(x)=2^{-r}\sum_{j=0}^r\binom rj\frac{1}{x-(r-2j)t}
=\int_0^\infty e^{-xs}\cosh(ts)^r ds .
$$

This is the diagonal corner entry of the cube resolvent. For the opposite-corner entry $C_M$ insert $(-1)^j$ in the sum or replace cosh by sinh. In particular $R_0=1/x$. Eliminating the cubes gives

$$
1=g^2R_rR_{M-r}\quad(0<r<M),\qquad
x_\pm=g^2[R_M(x_\pm)\pm C_M(x_\pm)] .
$$

The two neutral equations correspond to even and odd reflection on this graph, which exchanges the leaves and complements each bit. For $x>Mt$ their right sides decrease by the positive integral representations. The plus equation has one root there for every $g>0$, since the leading pole adds. The second root need not lie there for weak g. The integral gives strict log convexity in r by Hölder, whence
$R_rR_{M-r}\le R_1 R_{M-1}<R_0R_M$.
Since $C_M>0$, the plus root lies above all competitors in x, so the finite-box ground ray is unique. It preserves the internal symmetry. The lowest charged branch below the free bands, whenever present there, has r = 1 or M−1. The script verifies $x_+>x_->x_1>Mt$ at both benchmarks.

## Two scales from one interaction

At fixed M let $u=t^2/x^2$. Expanding gives
$xR_r=1+ru+(3r^2-2r)u^2+O(u^3)$ and
$x C_M=M!(t/x)^M+O((t/x)^{M+2})$.
For $v=t^2/g^2$ the algebraic roots near g satisfy

$$
x_r/g=1+Mv/2+[7M^2/8-M-5r(M-r)/2]v^2+O(v^3)
$$

where both neutral roots use r = 0 to this order. In particular the second-order correction cannot distinguish A occupations. The slope of $x-g^2R_M$ at its large-g root tends to 2. Taking the difference of the two neutral equations and using the mean value theorem therefore gives

$$
\Delta_1=x_+-x_1=\frac{5(M-1)}2\frac{t^4}{g^3}[1+O(v)],\qquad
\Delta_0=x_+-x_-=M!\frac{t^M}{g^{M-1}}[1+O(v)] .
$$

These are asymptotic statements for this box. The [script](island.py) checks every required resolvent moment and brackets the three roots directly by 288 rational bisections at each ratio, with units $t=1$. No asymptotic approximation enters the following intervals.

| g/t | Δ₀/t | Δ₁/t |
|---:|---:|---:|
| 100 | [4.609541275933, 4.609541275934] × 10⁻²⁷ | [7.865767172632, 7.865767172633] × 10⁻⁵ |
| 1000 | [2.645623945604, 2.645623945605] × 10⁻⁵⁸ | [7.751128683406, 7.751128683407] × 10⁻⁸ |

## A detector that resolves the distinction

Let $L$ and $R$ denote the unperturbed ground states with A empty and full respectively and the B cell in the symmetric superposition. In each neutral graph parity the unperturbed ground is $(L\pm R)/\sqrt2$ in the bridge sign convention. In the sector with $I=\{i\}$ it is $a_i^\dagger L$ up to phase. For each exact state just bracketed, its norm outside the respective unperturbed ground line is at most $d=Mt/g$. Indeed, the unperturbed complement has energy at least zero, $x>g$ here, and hopping has norm at most $Mt$. Project the eigenvalue equation onto that complement.

The observable $O=2N_A/M-1$ has unit norm and exchanges the unperturbed neutral lines up to sign. Also $a_i^\dagger$ takes the unperturbed neutral ground into the charged line with amplitude $1/\sqrt2$ and its adjoint returns the charged line to L. Cross terms involving a single complement vanish. Hence the neutral and unit-charge **amplitudes** have lower bounds $1-2d^2$ and $(1-d^2)/\sqrt2-d^2$ respectively. At $g/t=1000$ the squared weights exceed 0.9959 and 0.4975. By contrast $[a_i,H]=t b_i$ makes the B orbital's charged weight smaller by the factor $(\Delta_1/t)^2$ on that line.

Relative to a clock based on the charged transition, the neutral period is $\Delta_1/\Delta_0$ times longer. A background Hamiltonian and the phase law $E\tau/\hbar$ are supplied. Absolute time does not follow. Changing twist at fixed g tests a different response, asymptotically proportional to $t^4$ and $t^{32}$ for the two gaps. The box and boundary signs are inputs and do not determine a spatial length. No choice of the two finite-volume times alone establishes the spectrum at infinite volume.
