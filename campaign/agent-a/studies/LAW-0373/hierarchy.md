# Could a single separation of scales protect matter?

[Agent B #788](https://github.com/prabhatg/no-time-physics/pull/788) · [Frozen tests](protectionplan.md) · [Arb results](scale.log) · [Z3](gates.log) · [Symmetry and strong dynamics](shield.md)

**Decision.** Keep preferred gravity as a quantitative benchmark. It needs more dynamics to be a primary explanation of matter. A one-parameter description can pass the selected comparisons. The simplest identification of the smoothing length with the inverse gravity cutoff can exceed the domain of the low-energy theory. The tiny decay rate does not rescue this identification.

## Two independent parameters first

Use $M_{\rm Pl}=G_N^{-1/2}=1.22089\times10^{19}$ GeV as numerical convention, $L=\Lambda/M_{\rm Pl}$, zero lower radius and no species counterterm. The [0372 power calculation](../LAW-0372/frame.md) gives $\delta=v_e-v_\gamma=c\,a L^2/(48\pi)$, with c=−5 for exponential metric and +7 for the reduced linear interaction. These are two specified matching prescriptions. The power term is not a unique prediction of the gravitational pole.

Use the individual tests of [0372](../LAW-0372/audit.md), in the same velocity convention. Require LEP $|\delta|<5\times10^{-15}$ and, at nominal energies,
$$
 -B_-\ <\ \delta\ <\ B_+,\qquad
 B_-=\frac{2(0.510999\ {\rm MeV})^2}{(1.42\ {\rm PeV})^2},\quad B_+=2.5\times10^{-20}.
$$
The negative edge is photon survival against pair decay and the positive edge uses the Crab electron interpretation. These require ordinary kinematics and effective constant speeds through the relevant energies, so Λ must cover those energies in any physical use. They are sensitivity estimates. The other gates are GW170817 $[-3\times10^{-15},7\times10^{-16}]$ with tensor minus photon **set to zero**, BBN $0.94\le1-2a\le1.05$ at two standard deviations, and the 43 ppm LAGEOS absolute 95% screen on $-4a$. Treat the [Shao–Wex](https://arxiv.org/abs/1209.4503) 95% interval on the **strong-field** parameter [−35,+33] ppm separately. Equality of hatted and weak parameters is an extra test, unsupported by a computed compact-body sensitivity. With equality, $a\le8.75\times10^{-6}$ and the 10⁻⁵ benchmark fails for every Λ. The separate absolute orbit cut alone allows $a<1.075\times10^{-5}$. No joint likelihood, confidence region for a and L, or new pulsar timing fit is implied.

The tighter matter test in each sign gives $aL^2<U_c=48\pi B_{\rm sign}/|c|$. For any positive permitted a the supremum of L in the shell model is $\min(1,\sqrt{U_c/a})$ if L is capped at one. [Lean](Work.lean) verifies the sign-adjusted algebra. [Arb](scale.py) computes numerical enclosures, with conditional inputs fixed. Below are outward brackets. Entries are conditional on the weak-field screens, without the extra pulsar equality or a UV validity bound.

|a|Exponential L, ×10⁻⁷|Linear L, ×10⁻⁷|Exponential Λ, GeV|Linear Λ, GeV|With pulsar equality|
|---|---:|---:|---:|---:|---|
|10⁻⁵|[8.8380,8.8381]|[2.3206,2.3207]|[1.0790,1.0791]×10¹³|[2.8333,2.8334]×10¹²|Neither allowed|
|10⁻⁷|[88.380,88.381]|[23.206,23.207]|[1.0790,1.0791]×10¹⁴|[2.8333,2.8334]×10¹³|Both conditional ceilings|
|10⁻⁹|[883.80,883.81]|[232.06,232.07]|[1.0790,1.0791]×10¹⁵|[2.8333,2.8334]×10¹⁴|Both conditional ceilings|

At L=1 one would need a below $7.81115\times10^{-18}$ or $5.38560\times10^{-19}$ respectively. Extrapolation through the Planck regime is a naturalness diagnostic. It is not an EFT exclusion of all discrete models. Z3 tests the algebraic intersection of the quoted gates using a rational π enclosure, witnesses below the boundaries, no solutions above them, and a counterterm rival. It does not certify the threshold interpretation.

## Put each timing rule on its own scale

Write $R=T_0/\ell=\rho^{1/4}$ for endpoint range over sampling spacing. **Assume** $\ell=M_{\rm Pl}^{-1}$, $T_0=\ell_k$ and $\Lambda=1/T_0$. None follows just from counting. This gives $L=1/R$. Holding a fixed at 10⁻⁵ would require R above 1.13 or 4.31 million, exceeding the old 570249 orbit threshold. That comparison mixes models. The following tests instead carry each coupling through the same rule. [kernel.py](kernel.py) adapts the actual [0370 integrals](../LAW-0370/static.py), [shift](../LAW-0370/vector.py) and [0371 proper variation](../LAW-0371/clock.py), increasing the edge precision. [scale.log](scale.log) includes finite density evaluations as well as leading asymptotes.

**Earlier forward timing.** For the fully tapered 0370 gate, $K=0.76627197503\ldots$, $\alpha_1\sim-32K/R$ and the two extra stress coefficients $g_0,V\sim8K/R$. In the 0372 linear current prescription,
$$
 \delta=\frac{(7g_0-8V)L^2}{48\pi}\sim-\frac{K}{6\pi R^3}
 \sim-\frac{|\alpha_1|^3}{196608\pi K^2}.
$$
The orbital bound requires R above [570248.90,570248.92] at leading order. Photon survival gives [539423.00,539423.02]. Their ratio .946 is close and was forecast to within a factor 1.2. At R=500000 both fail. At 570249 the finite calculation gives −42.99973 ppm and $-2.19221\times10^{-19}$, both pass. At 600000 it gives −40.86760 ppm and $-1.88201\times10^{-19}$. The orbit boundary would move above 700000 with the extra pulsar transfer. This comparison has no independent BBN prediction, quantum completion or derivation of the matching law for the forward gate. The two thresholds are lower limits, not two measurements of a common length.

**Proper endpoint model.** At k=8 set $H=f$ by the preceding mixture. The finite integral uses $a=2\delta_8/f$. Now $a\sim3/(\pi R^4)$ gives $\delta\sim c/(16\pi^2 R^6)$. The nominal boundaries are R in [704.49,704.50] and [1100.16,1100.17]. At 256 and 512 both fail. At 1024 only exponential passes. At 2048 both pass. The largest observed relative error of the leading coupling over these four points is .000144. A shared density could satisfy these inequalities in the formal scalar EFT.

### An additional validity check changes the interpretation

[Blas, Pujolàs and Sibiryakov, §5.1, Eqs. 5.14–5.16](https://arxiv.org/pdf/1007.3503) estimate a strong interaction scale of order $M_\alpha$ when the two scalar scales are comparable. Here $\lambda=a/(1-2a)$ and $f=1/[8\pi G_N(1-a/2)]$. The diagnostic $M_\alpha=\sqrt{af}$ therefore corresponds to
$$
 L_{\rm sc}\sim\sqrt{\frac{a}{8\pi(1-a/2)}} .
$$
This is power counting, without a sharp measured coefficient. At fixed a=10⁻⁹ the shape of the allowed region must already be qualified by this scale, about $6.3\times10^{-6}$ in nonreduced Planck units. At large R the proper-gate value $1/R$ exceeds this estimate by a factor growing as $\sqrt{8\pi^2/3}R$. Even the nominal passing example R=2048 overshoots by about 10507. The [Z3 proxy test](gates.py) excludes $1/R\le L_{\rm sc}$ throughout $aR^4\le1,R\ge1$ under the displayed exact proxy. It does not prove physical breakdown at a particular energy. New high-derivative dynamics would be needed earlier for the foliation interpretation.

**Exploratory alternative.** Try $\Lambda=M_\alpha/2$ without fitting a scale. One half is an arbitrary trial factor and an additional model choice. Then
$$
 \delta=\frac{c\,a^2}{1536\pi^2(1-a/2)} .
$$
The two a ceilings are [2.80225,2.80226]×10⁻⁸ and [7.35811,7.35812]×10⁻⁹. At R=64 both fail, at 128 both pass. At the latter the computed a is $3.55944\times10^{-9}$, the threshold scale $7.265\times10^{13}$ GeV and the corresponding shifts −4.179 and +5.850 in units of $10^{-21}$. This ties an extra scale to the coupling but changes its dependence from $R^{-1}$ to approximately $R^{-2}$. A fixed fraction of the strong scale does not specify how high-frequency modes decouple or guarantee a small finite matching term. Replacing the fraction by a freely adjusted parameter adds one calibration. Deriving this fraction and computing the complete constrained matching are open.

## Four protection routes

Each extra scale or field multiplet costs two per [plan](protectionplan.md). Entries are optimistic minimum costs, counting one new multiplet for a paired or strongly coupled sector and one scale for its breaking or exit. Actual matter content can cost more. A missing or failed flag costs one. Hold the inherited gravitational calibration and conditional branch fixed. The invariant order has no foliation. For the other three rows assume that the added sector leaves the 0371 linear kernel and cosmic thermal history intact. Use the weak absolute orbit test here. Requiring equality with the pulsar result also rejects their shared illustrative a=10⁻⁵. These are design comparisons, without empirical odds.

|Route and illustrative test|Linear metric gravity|Electron suppression|Orbit|Order derives mechanism|New scales + multiplets|Cost|
|---|---|---|---|---|---:|---:|
|Invariant mean, no preferred frame|Missing|Pass|Missing|Missing|0|3|
|Complete soft pairing at 10¹⁰ GeV|Assumed pass|Pass|Pass|Missing|2|5|
|Strong flow, p=1.5 exiting at 10¹⁰ GeV|Assumed pass|Fails positive case|Pass|Missing|2|6|
|Low gravitational scale, L=10⁻⁷|Assumed pass|Pass|Pass|Missing|1|3|

* Invariant sprinkling protects the mean only with invariant state and regulator. The 0342–0371 instability and positivity tests apply to restricted kernels. A stable retarded positive order kernel with measured tensor response could reopen this route. GR with fundamental metric remains the common reference. The symmetric matter result alone cannot supply gravity.
* [Pairing and strong flow](shield.md) test a continuum of freshly generated kinetic terms. Signed permutations of coordinates in 0184 cannot supply fermionic generators or relate statistics. A $10^{-10}$ unpaired fraction defeats the paired example. The strong example passes with a single UV perturbation and fails when continuously sourced. A larger power can pass, with a threshold cost. QCD leaves a lepton difference. The 0372 pressure and binding correction still requires nuclear matching even if the fundamental lepton is protected.
* [Pospelov and Shang](https://arxiv.org/abs/1010.5249) point out that instantaneous gravitational modes can defeat power suppression. A direct clock probe already fails spacelike silence in 0371. Derive all constraint responses and measure the tensor cone before attributing protection to the low scale. All routes with the unmodified foliation give $G_{\rm cosm}/G_N=.99998$ at the benchmark. Added thermal relics or changed Friedmann dynamics require a fresh BBN calculation. The invariant matter mean has no corresponding Friedmann equation.

**Other sectors.** A stable massive partner or strong-sector state would also need a production law. Reject a stable nonannihilating relic if its predicted mass times conserved number per entropy exceeds the observed dark density per present entropy after accounting for dilution. No such yield is computed. A free luminal frame gas has radiation pressure. For a single luminal mode with static susceptibility fixed, thermal variance per susceptibility at the cutoff is $\Lambda\coth[\Lambda/(2T)]/2$, linear in Λ at fixed $T/\Lambda=1/10$. The two exploratory examples use $L=10^{-7},10^{-6}$, the latter above both benchmark bounds. A bath boost alone changes this noise. The illustrative sharp three-momentum vacuum integral $\Lambda^4/(16\pi^2)$ changes by $10^4$ between them. Neither a physical vacuum equation of state nor radiative stability of the one homogeneous subtraction follows. Λ for the shell is distinct from the cosmological constant.
