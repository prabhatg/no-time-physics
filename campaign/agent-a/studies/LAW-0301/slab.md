# A mirror can move even when the cap looks empty

[Forecast](forecast.md) · [Agent B challenge](b-plan.md) · [Exact and interval outputs](slab.log) · [Finite sweep](sweep.log)

Use the [periodic Wilson slab](../LAW-0298/dynamics.md) with cubic even periods at least four, internal depth N, unit spatial hopping and no external field. Add independent copies of the [Spin(10) squares](../LAW-0300/local.md) on B at depth N. Thus $H=K+g\sum D_x$ with $D_x=136-\sum J_{xa}^2$. Energies here use the unit hopping, so the first wrong-corner hopping is 2. Hamiltonian time and the grid are inputs.

## Which layer to measure

Let $t=\sum(1-\cos k_i)$, $s=\pm|\sin k|$ the helicity energy, $S=\sum_{j=0}^{N-1}t^{2j}$ and $c=t^N/\sqrt S$. In this helicity take the normalized A annihilator a with layer weights $t^{j-1}/\sqrt S$ and matching b on the final B. Every intermediate column cancels. Thus $[H,a]=-sa-cb$. For combined addition and removal spectral measures at signed frequencies (removal gets a minus sign), in any eigenstate or stationary mixture,
$$(\omega-s)^2d\mu_a=c^2d\mu_b.$$
Each mass is one. At any wrong corner $s=0$ and
$$\mu_a([-\delta,\delta])=\mu_a(\{0\})+c^2\int_{0<|\omega|\le\delta}\omega^{-2}d\mu_b.$$
For a simple ground after removing free factors the zero atom vanishes. The full inverse moment is then exactly $\sum_{j=1}^N t^{-2j}$ for **every** coupling and period, including 1–30 in first-corner units. For degenerate grounds subtract $\mu_a(\{0\})/c^2$. The inverse moment over a low window is the discriminant. A small bare B weight alone can mislead since it is at most $\delta^2/c^2$ there.

The [scan](sweep.py) covers t=2,4,6 with multiplicities 3,3,1 at L=4 through 128 and N=1 through 16. At N=1 these full moments are 1/4, 1/16, 1/36. Their depth limits are 1/3, 1/15 and 1/35. At N=4 the first A layer has weight 1/85, 1/4369 or 1/47989 in the corresponding diagnostic. The last A layer has at least .75 in every depth. At the desired corner t vanishes. At axial momentum π/16 the weight outside 10% of the desired free energy is at most .000359 at depth two and $4.89\times10^{-11}$ at depth four by the exact second moment. The protected zero at k=0 alone would have been insufficient.

## A bound for the physical interacting system

**Analytical.** In doubled weights each term of $4(C_{11}-C_{10})$ differs from twice the occupation parity by a multiple of four. Both weights have that parity, and their Weyl shifts differ by two. The sum over five coordinates retains the same residue. Thus $e^{2\pi iD}$ is parity. For a cap annihilator define the odd local inverse
$$X=\frac1{2i}\int_0^{2\pi}e^{ivD}b e^{-ivD}\,dv,\qquad [D,X]=b.$$
The endpoint is −b. This inversion avoids assumptions about a defect density or a low-temperature ensemble. In the column norm $\|Y\|_+^2=\|\{Y^\dagger,Y\}\|$, one has $\|X\|_+\le\pi$ by triangle. Odd operators on disjoint cells anticommute, giving the same bound for normalized Fourier sums.

A bound for $\|[K,X_k]\|_+$ is $B=\pi(384+96\sqrt6)<1947$. For each displacement the A–B hops form a matching, with edge norm at most 32 times the hopping. The commutator costs twice this, summed over weights $3+6/2$. For each of the three axes, B–B edges have norm at most 16. Combine endpoint X fields on the same edge, costing $\sqrt2\pi$. Each edge overlaps itself and two neighbors. The column norm squared of the edge sum costs at most three times the sum of squares by Cauchy on overlapping pairs after cancellation of distant anticommutators. This gives the stated constant. Terms disjoint from X drop out.

The dressed field $a+cX_k/g$ has residual $c([K,X_k]+sX_k)/g$ under commutation plus s. Taking the spectral second moment above radius δ around s and undoing the dressing gives
$$\sqrt{\mu_a(|\omega-s|>\delta)}
\le \frac{c}{g}\left[\pi+\frac{B+\pi|s|}{\delta}\right].$$
The estimate holds at fixed g independent of volume, depth and temperature. At $g=10^6$ all seven wrong corners have more than **98.67%** inside .1. Every momentum in the seven cubes of half-side 1/40 has $|s|<.05$. Applying the .05 bound there retains over **94.54%** inside .1. Thus a nonzero fraction of momentum space survives. Summing the normalized probes for both spins and 16 flavors gives over .0001065 units of low response per spatial site in the large-L limit. This is spectral weight, not a count of independent particles.

**Independent ground check.** At a single cap in a ground state reset that site to G, retaining the other reduced state. The hopping star has norm below 111 and norm below 14 on the local G sector as in the [earlier star proof](../LAW-0298/dynamics.md). Here the same one-body contractions follow from the square singlet. The defect probability obeys $\sqrt q\le28/(9g-111)$ for positive denominator. Replace X by $(QbP-PbQ)/14.5$ with P the singlet and Q its complement. The omitted term is QbQ with column norm on the state at most $\sqrt q$. Commuting the star through b costs at most $\sqrt{12}$. On the two orthogonal input sectors the two pieces before division cost at most $\sqrt{12}+14$ and 14, giving a combined bound $\sqrt{492}$. A commutator and the 25 overlapping translated stars cost at most $2\sqrt{50\cdot492}<314$. Thus the square-root tail at a corner is also bounded by
$$\frac c{14.5g}+\frac c\delta\left(\frac{28}{9g-111}+\frac{314}{14.5g}\right).$$
At g=10000 this gives at least **97.77%** inside .1 for every corner. At g=1 or 100 we get no positive lower weight from this method.

## Interacting on the entire mirror half

Let the weak half end at depth m. If every B from m onward is strongly coupled, including the option of strongly coupling both A and B beyond m, truncate the diagnostic at $A_m$. The same estimates apply with N replaced by m. Extra cell interactions commute with the odd local inverse at $B_m$. The interface moves.

If only complete cells $A_j,B_j$, $j>m$, are strong, $B_m(0)$ couples only to $A_{m+1}(0)$ with modulus one. The same inverse on that strong A cell has an extra interlayer matching of weight one. Use $B+64\pi$ in the bound with c=1. At $10^6$ at least **99.95%** remains within .1. This is the mirror at zero momentum of the shortened weak slab. Its first A partner at zero remains free. At infinite strength projection gives exactly the shorter free slab, so its wrong corners can be heavy while it still fails chirality. No conclusion here requires a strictly zero pole at finite g.

## Intermediate coupling and measurement

[Two-contact bounds](pair.md) give a positive finite splitting from g/t=20 in the scan and a very small charge-two first excitation at larger ratios. On general mobile boxes the odd gap in a parity eigenstate is at most c in hopping units by the second moment of a at a wrong corner. With a simple symmetric ground the neutral occupation $2a^\dagger a-1$ has zero mean at a corner by particle-hole inversion and spin symmetry. Its commutator norm is at most 4c. Dressing a as above changes the occupation by at most $2(\epsilon+\epsilon^2)$, $\epsilon=c\pi/g$, since X is odd and independent of the A mode. The bound on the cross term follows in the empty and full A blocks. Project off the ground. The neutral gap is at most $4(1+\epsilon)c B/[g(1-2\epsilon-2\epsilon^2)]$ when the denominator is positive. This observable has zero net number change and momentum, without a guarantee of being a Spin(10) singlet. These broad upper bounds leave zero as a possible lower limit. No coupling in 1–30 has been shown to suppress the wrong response with growing volume. The comparable-coupling problem is still open.

**Physical reference.** In the flat trivial-holonomy sector of a static order-four link theory gauge the common fermion phase. Supply a zero-energy four-state reference at one site. For each annihilator parallel-transport its phase to the reference by a path product, then raise the reference charge by one. Adjoint insertion reverses both. Gauss projection is an isometry from states of net zero charge including the reference, since the only gauge transformations stabilizing the trivial connection are constant. Entangle each total matter charge with its compensating reference basis state. The two dressed insertions then reproduce the original matrix elements and energies exactly in the trivial gauge. This implements the low-weight test with a neutral apparatus. It costs a charge reservoir, a path and fixed holonomy. Fixed bare fields without the reference do not act within the physical sector. Electric fluctuations and a full chiral gauge completion remain untested.
