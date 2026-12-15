# Compact charged motion and a frozen magnetic field

**Verdict.** An integer electric register permits a single charged hop compatible with exact Gauss constraints. With no electric term the magnetic holonomy cannot respond, even though a mobile particle has nonzero vacuum polarization in a *prescribed* background. An induced coefficient from that external experiment does not by itself supply dynamics of this compact Hamiltonian.

Internal audit of Agent B's review of #393 and one-face script. The [design](protocol.md) uses B's register orientation, the common mass .1 and the Wilson and continuous-time staggered alternatives. The [new evaluator](test.py) uses an infinite register in the angle representation and explicit fermionic transfer. There is no electric truncation, physical measurement or relativistic vacuum in this interferometer.

## Exact local charge

On every oriented link x to y use $E|l⟩=l|l⟩$ and $U|l⟩=|l-1⟩$ for all integer l. Impose
$$
 G_x=n_x-b_x-(\operatorname{div} E)_x=0,\qquad
 \operatorname{div} E=E_{out}-E_{in}.
$$
Wilson has four components and $b_x=2$. The one-component staggered carrier has $b_x=(1-ε_x)/2$, $ε_x=(-1)^{x+y+z}$. A forward term $c_y^† T_i U c_x$ reduces n and divergence together at x, increasing both at y. Its reverse is the adjoint. Pauli blocking changes no constraint. The spatially compact lattice must have zero total subtracted charge. No continuous uniform fractional background is needed in this example.

Choose units with carrier speed, spacing and ℏ one. Wilson r=1 has onsite $(m+3)β$ and $T_i=(iα_i-β)/2$. Staggered has onsite $m ε_x$ and $T_i=i(-1)^{\sum_{j<i} x_j}/2$. These choices give unit bare slopes at zero mass. They are distinct matter contents. The topological and gauge argument does not depend on spin or species.

**Which field can move?** Every link U commutes with H and with all other links. Each gauge-invariant loop product W commutes with every G and H. At any time the response commutator of W with a second loop is exactly zero. In fact the loop is unchanged by any time-dependent matter drive built solely from the same angle and matter operators. E can change as matter moves. Since E does not occur in H its change cannot affect U. In a gauge-fixed angle representation the theory is a direct integral of independent background-field Hamiltonians. This is dynamical sector separation under the specified evolution, not absolute superselection for all gauge-invariant observables. Electric operators are gauge invariant and can connect such sectors.

On a finite graph with at least one independent cycle, any admissible electric configuration has infinitely many orthogonal integer circulation translates. H is bounded at finite volume with these fermions and unitary links, so the full thermal trace is infinite at every finite inverse temperature. Gibbs or vacuum calculations at fixed holonomy are conditional. A finite uniform interval of E with hard shift boundaries can give spurious motion because the cut shifts cease to commute with their adjoints. Supplying $g_E^2 E^2/2$ makes the forward shift change that energy by $g_E^2(1-2l)/2$. It preserves Gauss, introduces a second coefficient and breaks the obstruction. Adding only a magnetic function of the links does not. This conclusion also applies to pure coordinate multiplication by non-Abelian link matrices without electric generators in H, for singlet traced loops.

## An operational π test

Use vertices 0,1,2,3 around the xy square beginning at (0,0), then (1,0),(1,1),(0,1). Add two parked vertices 4,5 at (0,2),(1,2). The six oriented links are 01,12,32,03,34,45. Only the first four transmit. Switching and the supplied continuous time are apparatus inputs. Keep the cubic Wilson diagonal term even on this patch. Fill every component at 0,4,5 with all others empty. This **excited half-filled preparation** lets one tagged carrier change site while every other matter occupation returns to its initial value. It differs from a filled negative-energy sea. In link order, reference electric configurations are (4,2,0,−2,−4,−2) and (1,0,0,0,−1,0) respectively. Both satisfy local neutrality. The two shortest routes leave different flux strings, separated by the circulation (1,1,−1,−1,0,0).

Count success only if the chosen particle moves from 0 to 2 with all other occupations restored. For Wilson use the same β-positive, spin +x component at both ends. At fixed holonomy Φ put its phase on link 12. The amplitude is the occupied minor of the one-body evolution with the tagged row replaced by its destination. Every other final pattern counts as failure. Orthonormality of the evolved columns gives total probability one by Cauchy–Binet. The leading transfer probabilities are
$$
 P(t|Φ)=t^4(1\pm\cos Φ)/32+O(t^5),
$$
plus for Wilson and minus for staggered. The two ordered Pauli products differ in the z-spin term whose expectation vanishes for the chosen spin. The staggered signs contribute an intrinsic minus around a face.

The destructive case remains zero at finite time. Reflect across the diagonal 02. For the negative loop sign (Wilson π or staggered zero) the reflected scalar links are restored by a sign at site 2. For Wilson also exchange x and y spin axes by a π rotation about their bisector. The filled site is invariant up to a phase, and the spin tag now points along +y. The amplitude for any common equatorial spin tag is unchanged since β times z-spin commutes with the planar evolution, so cross terms between its two eigenspaces vanish. The destination sign thus forces the amplitude to equal its own negative. The argument uses the chosen planar apparatus.

**Record and control.** A sharp integer configuration has uniform holonomy. Summing over the final register removes interference between paths of distinct winding. A coherent equal-amplitude packet of M consecutive circulation translates, phased to center at Φ₀, gives angular density relative to normalized Haar measure
$$
 p_M(Φ)=\frac1M\left|\sum_{j=0}^{M-1}e^{ij(Φ-Φ_0)}\right|^2.
$$
The shortest-path interference is multiplied by $1-1/M$. At finite times other windings contribute. A prescribed angle is the ideal sharp-angle limit, not a normalizable vector on the infinite integer orbit. The scan changes the preparation. It does not drive a magnetic field with H. At M=1 the record is perfectly distinguishing for different windings and varying Φ₀ does nothing.

| Carrier and preparation at t=1 | Probability at 0 | Probability at π | Signed contrast |
|---|---:|---:|---:|
| Wilson prescribed | .01039545 | 0 | +1 |
| Wilson sharp E | .00504065 | .00504065 | 0 |
| Wilson M=8 | .00970612 | .00061079 | +.881594 |
| Staggered prescribed | 0 | .05271125 | −1 |
| Staggered sharp E | .02634602 | .02634602 | 0 |
| Staggered M=8 | .00329205 | .04941440 | −.875080 |

Signed contrast is the difference divided by the sum at the two settings. Its magnitude is the two-setting visibility. These samples alone do not prove where the extrema of a general fringe occur. [All records](test.log) include M=2 and earlier observation times. M=0 in the log denotes a prescribed holonomy. The 64- and 256-point integrations agree to 1e−10 absolute. Zero predictions round to numerical probabilities below 1e−30. This is a convergence check rather than a certified floating-point bound.

Run `bash replay.sh` with the parent dependencies. Eight Z3 exclusions and two witnesses concern charge, orientation, integer electric change and the finite-record bound. The exact commutators, symmetry and Gibbs argument are analytical. The tested ring is external to the projected mobile-defect calculation. Its contrast cannot establish a dynamical photon or shared limiting speed.
