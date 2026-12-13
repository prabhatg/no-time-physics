# Charged matter · what was integrated out?

## Three logically different statements

1. Gauge fixing the κ-symmetric action gives an open cone for the brane's own fermions [by a kinetic identity](signature.md).
2. A short stretched string supplies light charged matter with a mass set by the separation. Its weak-background field-theory threshold can be computed.
3. Extending that multiplet by minimal coupling to a single field-dependent metric G at finite bias is a **matching prescription**. We calculate its consequences and compare it to coupling on g. Neither is claimed to be the complete two-boundary string amplitude.

Use $\hbar=c=1$, $T>0$, $\kappa=1/T$, $\alpha=e^2/(4\pi)$, canonically normalized electromagnetic field, $S=(\mathbf E^2-\mathbf B^2)/2$, $P=\mathbf E\cdot\mathbf B$. T has mass dimension four. Write $\mathcal L=\sqrt{-g}\,U(S,P)$ with tree term $U_0=-T\sqrt{1-2\kappa S-\kappa^2P^2}$. Keep the volume term because it sets the kinetic energy of the normal bending mode. Evaluate in an orthonormal frame of the induced g. Constant nonzero affine scalar gradients are included by the frame transformation, so a magnetic coordinate component need not equal the invariant magnetic amplitude.

**Matter choice.** Consider one probe D3 and one D7 with four mixed boundary directions and proper transverse separation ℓ. In the flat, weak-coupling low-energy limit the light 3–7 and 7–3 sector gives one four-dimensional charged hypermultiplet. The string energy $m=\ell/(2\pi\alpha')$ uses string tension, distinct from T. The four mixed directions make the NS zero-point shift $-1/2+4/8=0$, matching the R sector. After projection and including opposite orientations there are two complex scalars and one Dirac fermion, with equal absolute charge. See [D3/D7 example](https://arxiv.org/abs/0811.0198) and [flavor branes](https://arxiv.org/abs/hep-th/0211107). Treat the D7 gauge field as a nondynamical flavor reference. Take a co-moving bending deformation that keeps the proper mass fixed. Relative motion of the branes is a separate Higgs degree of freedom and can introduce additional operators.

For two parallel D3s, Higgsing $U(2)\to U(1)^2$ instead gives a charged massive vector multiplet of the relative Abelian group. A complex vector eats one of six complex off-diagonal scalars, leaving five complex scalars, and the fermions give four Dirac fields. A complex field here includes both charge signs. Use its canonically normalized relative charge e. Do not double count orientations. In the field-theory limit the tree BI scale may decouple. A finite single T for a relative mode is additional matching data.

The approximation requires momenta and inverse profile lengths well below every integrated mass, masses well below the string tower, $|e F|\ll m^2$ and weak coupling. Keep the real local weak-field series. Pair production, magnetic vector instability at strong bias, string towers, light dynamical moduli and gravitational backreaction are excluded. The charged scalar and vector sectors below are matter determinants, without a claim that the finite-G prescription completes supersymmetry.

## Proper-time derivation

In an orthonormal parallel-field frame of the **chosen loop metric**, put $x=eBs,\ y=eEs$ and $K=(x/\sinh x)(y/\sin y)$. The proper-time density is $e^{-m^2s}K/(16\pi^2s^3)$ times the following weights. The orbital trace supplies K from the two oscillator planes, analytically continuing the electric plane. The spin trace gives the weights.

| Matter, one charge pair | Weight multiplying K |
|---|---|
| Complex scalar | 1 |
| Dirac | $-2\cosh x\cos y$ |
| Massive gauge vector, gyromagnetic ratio 2 | $2\cosh 2x+2\cos 2y-1$ |

The Dirac square gives a half determinant and the Grassmann sign. The vector's four polarizations in background gauge combine with Goldstone and ghost determinants to remove one scalar. The parallel D3 sum is $4(\cosh x-\cos y)^2$. These are standard weak-field techniques, see [Dunne](https://arxiv.org/abs/hep-th/0406216) and [Rebhan and Turk](https://arxiv.org/abs/1701.07375).

Subtract the entire volume and quadratic terms in that loop metric. At degree $2j$ the integral contributes $\Gamma(2j-2)/m^{4j-4}$. Define $U_j=\alpha^2 e^{2j-4}/m^{4j-4}$. The [exact expansion](loops.py) matches monomials in parallel E,B to Lorentz invariants. Each pair in the middle columns multiplies $(S^2,P^2)$ or $(S^3,SP^2)$ in that metric, in units of $U_2$ or $U_3$.

| Matter | Quartic | Sextic |
|---|---|---|
| Dirac | (8/45, 14/45) | (64/315, 104/315) |
| One complex scalar | (7/90, 1/90) | (31/315, 11/315) |
| Massive vector | (29/10, 27/10) | (−137/105, −157/105) |
| Hyper | (1/3, 1/3) | (2/5, 2/5) |
| Parallel D3 vector multiplet | (4, 4) | (0, 0) |

For the hyper the eighth-order triple in units of $U_4$ on $(S^4,S^2P^2,P^4)$ is $(34/21,124/63,22/63)$. The vector multiplet gives $(8,16,8)$. [All coefficients](coefficients.csv). With one fermion and two scalar partners of common mass $m_s$, the one-loop quartic difference is

$$\boxed{b-a=\frac{2\alpha^2}{15}(m_f^{-4}-m_s^{-4})}.$$

The sign reverses for lighter scalars. In units $\alpha^2/m_f^4$, the gaps for mass ratios 1/2,1,2 and infinite are −2, 0, 1/8 and 2/15. The infinite value is a decoupling limit of the low-energy coefficient. For very heavy partners the ordinary electron prediction reappears below the electron mass, using the low-energy charge. A real low-energy electron has no known degenerate selectron. This toy is not a fit to observed particle content. Multiple charged sectors can cancel accidentally, so a null split cannot diagnose supersymmetry by itself. Higher loops can change the magnitude even in supersymmetric QED [as in this two-loop calculation](https://arxiv.org/abs/hep-th/0308136).

## The field-dependent metric matters

Let $D=1-2\kappa S-\kappa^2P^2$. In a parallel frame G has factors $1-\kappa E^2$ and $1+\kappa B^2$ on the two orthogonal planes. The measure and contractions give

$$\frac{\sqrt{-G}}{\sqrt{-g}}=D,\quad
S_G=\frac{S+2\kappa P^2-\kappa^2 S P^2}{D^2},\qquad P_G=P/D.$$

The one-loop answer on G, expressed in the physical g variables, is $D\,\ell(S_G,P_G)$ where ℓ here denotes the subtracted proper-time density integrated over s. Expand *before differentiating the observed response*, or differentiate the full expression including G. Holding G fixed when varying F misses terms. For loop coefficients $(a,b,c,d)$ through degree six, the pullback gives

$$a_G=a,\quad b_G=b,\quad c_G=c+6\kappa a,\quad d_G=d+4\kappa a+2\kappa b.$$

A residual volume counterterm $\Lambda D$ shifts the constant, Maxwell term and $P^2$ term by linked amounts, the last by $-\kappa^2\Lambda$. A Maxwell term $Z D S_G$ gives $Z[S+2\kappa(S^2+P^2)+\cdots]$. These are measurable matching choices once the tension and charge have been fixed. A different microscopic action could supply compensating finite terms. The Ward test is algebraic in this approximation. Replacing a wave potential a by $a+\lambda k$ leaves the perturbation $k\wedge a$ unchanged. Hence both contractions of the quadratic gauge symbol with k vanish. This does not prove a world-sheet anomaly cancellation or constrain all derivative terms.

## When the split returns

Use $X=B^2$ for a pure magnetic background along z, wave along x, and $n_i$ for **indices**, not frequencies. For parity-even U the exact low-derivative expressions are

$$n_y^2=\frac{U_S}{U_S-XU_{SS}},\quad
n_z^2=1+X\frac{U_{PP}}{U_S},\quad
n_\perp^2=\frac{U}{U+XU_S}.$$

The last mode is a normal scalar, discussed in [the rigidity test](rigidity.md). Insert $U=U_0+\epsilon\ell$ and differentiate at zero bookkeeping weight ε. For g the change in $n_z^2-n_y^2$ is

$$2(b-a)X+[3c-d+\kappa(b-5a)]X^2+O(X^3).$$

For G replace the bracket by $3c-d+\kappa(9a-b)$. These are first order in the loop, all tree-loop cross terms at the indicated powers included. See [the full expansion through X³](indices.csv). When $a=b=A$ and $c=d=C$ before conversion, the squared-index gap at $X^2$ is

| Metric | Coefficient | Meaning |
|---|---:|---|
| g | $2(C-2\kappa A)$ | Can vanish at one tuned tension |
| G | $2(C+4\kappa A)$ | Positive for the equal-mass hyper with positive tension |

For the hyper $A=\alpha^2/(3m^4)$ and $C=8\pi\alpha^3/(5m^8)$. The **ordinary index difference** has half these coefficients when the linear term vanishes. The sextic operator thus produces a quartic-in-B split. For the vector multiplet C=0. If the tree nonlinearity also decouples, the one-loop squared-index split first appears here at $-16U_4 X^3$, despite the nonzero quartic. This is a counterexample to a universal sixth-order claim. With finite κ the tree-loop term may already split the modes.

A normalization correction to Agent B's §4 matters. With total nonlinear Lagrangian $S+a(S^2+P^2)+c(S^3+SP^2)+\cdots$, the BI condition is **$c=2a^2$** in these conventions. Indeed $a=\kappa/2,\ c=\kappa^2/2$. Equivalently the ordinary index gap begins with $(c-2a^2)X^2$. Squaring a pure one-loop quartic generates a partial higher-loop result. It must not be counted as a complete two-loop matching. Nor can the $B^6$ index coefficient be inferred from an action truncated at $F^6$. The eighth-order terms contribute at that order.

### Discriminating measurements

Hold fixed the independently measured T, pump fluence and charge. A counterterm can fit a single bias since $d(X)=a_1 X+a_2 X^2$ vanishes at $X_0$ for $a_1=-a_2X_0$. At $2X_0$ it gives $2a_2 X_0^2$. Use both polarizations and a second bias with the same geometry. A still higher polynomial can match both. The independent pressure and pulse tests below avoid fitting higher coefficients to these same two measurements. No finite bin count establishes all-field universality.
