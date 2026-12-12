# Which records must return?

## A conditional quantum model

Start with equal amplitudes for launch or idle, and for one excitation of energy e at the center or the exterior reference. A local preparation selects a launch. The ideal packet has one occupied mode. The four mode transfers are emitter → outward field → receiver → inward field → emitter. [Packet table](packet.csv) checks occupation, including one failed cycle that routes the last packet into an orthogonal lost mode. This loss leaves the inner store depleted. No phase or successful return is credited to it. The angularly symmetric pulse is a thin-shell abstraction. The packet routing is prescribed and the [mechanical calculation](mechanism.md) supplies the distinct energies and impulses. A microscopic emitter Hamiltonian is still required.

With no backreaction the relative phase in radians, after removing single-qubit phases, is

$$
\theta=(e/\hbar)\left[C-N_0 T+(N-N_0)H\right].
$$

H is extra asymptotic holding time. Take ℏ=1, with no determination of its value. At q=.10 the first material gives the zero-hold phase −.0209995 and slope −.000280289 for e=.02. Fixed radii predict +.000468865. The independently reassembled finite insertion gives −.000281604. A hold of 11133.499 gives −π by design. At e=.034 the unchanged hold gives −1.7π and ideal negativity .226995. This second result tests the computation of the assumed common phase scale. A phase-only nonmetric Hamiltonian fits exactly. The additive control matches three branch energies and removes the mixed phase. The static q=.45 LAW-0106 mixed energy .001851373 was reproduced, but that shot is kinematically excluded here.

For the no-wait q=.1 orbit, C−N₀T is −2.341516 before multiplying by e. Repeating 67 ideal cycles at e=.02 gives a phase near −π. This result assumes the geometry, trigger and stores all reset. It is challenged below.

## Reversible records

[Implementation](records.py) conditions a finite record on the packet path. Site zero is the transported internal label and the others are local ancillary spins. In the ideal branch its logical state is returned with the emitter. Spins are degenerate with respect to the radial energy budget. Occupation alternates initially. This is a pure many-body state, without thermal averaging. The forward unitary uses 20 alternating nearest-neighbor layers of number-preserving exchanges $\exp[-i\theta_j(X_jX_{j+1}+Y_jY_{j+1})/2]$ and on-site phases. Run the exact inverse or bias each inverse exchange angle. These operations conserve occupation. They assume an ideal addressing sequence with zero net energy cost. A zero actuator record does not follow from this assumption.

The 20-site calculation evolves all 1,048,576 complex amplitudes. Number conservation restricts support to 184,756 basis states. In a second implementation the occupied orbitals evolve by a 20-by-20 single-particle matrix. The overlap is the determinant of its initially occupied minor, since adjacent exchanges act as fermion hopping in this open chain. [Agreement](echo.csv) is within $5\times10^{-16}$. A smaller explicit partial trace independently checks the density matrix. A uniform spread of inverse-angle offsets is integrated over degenerate internal labels. This spread is distinct from the energy acceptance width below.

Let $z=\langle E_0|E_1\rangle$. The joint state has amplitudes $(1,1,1,e^{-i\theta})/2$ tagged by the two source records. Trace by their Gram matrix and evaluate the negative eigenvalues of the partial transpose. The [density matrices](witness.csv) retain source phase and purity. The reported visibility is the environmental overlap magnitude, before averaging over the probe. At phase π the negativity is $|z|/2$.

| Inverse error (radians) | One-cycle overlap | Negativity at π |
|---|---:|---:|
| 0 | 1 | .500000 |
| .005 | .991386 | .495693 |
| .03 | .727361 | .363681 |
| .10 | .021815 | .010907 |
| No inverse | .003869 | .001935 |
| Distinguishing swap | 0 | 0 |

For K cycles with fresh independent records the overlap is $z^K$. For one reused record use the occupied minor of the Kth matrix power. At K=67 with .005 rad error the [negativities](repeat.csv) are .280054 and .000436 respectively. This difference is memory of coherent errors in this circuit. A fully dephased source, an orthogonal retained tag and an additive action each give zero within numerical precision.

In exact spherical symmetry the model treats the constrained gravitational field as fixed by the material state, with no separate radiative tensor modes. Identical final source data are assigned unit overlap for this part. A separate .8 overlap illustrates missing channels. The calculation does not quantize the full metric or evaluate nonspherical gravitational radiation. See [Danielson, Satishchandran and Wald](https://arxiv.org/abs/2112.10798) on the distinction between a static field and irreversible radiation records.

## When the clock gravitates

We now relax the test approximation. Place the excited clock on a shell at radius 2 so that the cavity outside it has mass $d=e-e^2/4$. The other branch stores the excitation at D. Keep the same two proper shell energies, post-kick elastic law and proper launch energy. Grant static supports the pressure needed in each initial configuration. Recompute the initial intershell mass, exterior mass and impulse at each event. Equal exterior coordinate time is not assumed. An excitation at D does not alter the annulus dynamics. [Probe scan](probe.csv) uses only the annulus clock for the return test.

At q=.10 the nominal tuned material misses by .000605 annulus units already at e=.000001. At .001 the mismatch grows to .627 and the pulse strikes the moving surface at a radius .05661 below the target. At .02 and .034 the inner shell fails to turn outside the radius-2 guard. No ideal 67-cycle phase can be claimed in these configurations. None of the [35 sampled outer slopes](scan.csv) preserved a valid turn above R=2 at .02 along the sampled zero-energy resonance. This is a limited search.

**Exploratory repair.** [Radial quadrature](stiffen.py) searches a continuous two-slope pressure law. The calibration targets are zero return mismatch at e=0 and .02. The independent [proper-time solver](dual.py) integrates through compression, reversal and expansion. It re-evaluates both impulses at the target crossings. Only a synchronized arrival justifies using those impulses to claim closure.

| Outer slope | Inner initial slope | Compressed slope | Transition radius | Max fitted mismatch | Miss at .010 | Miss at .034 |
|---:|---:|---:|---:|---:|---:|---:|
| .8 | .169920203 | 1 | 2.702898235 | 1.72 × 10⁻⁹ | −.094149 | +.479019 |
| .5 | .222672847 | .6 | 2.784252607 | 7.93 × 10⁻⁹ | −.417473 | +2.226372 |

Values are rounded. Use [dual.csv](dual.csv) for exact fitted inputs, pressure ratios, perturbations and clocks. The first design gives D durations 39.87855 and 39.94224 in its two fitted branches. Thus a local mechanical return can coexist with an external timing record. No joint phase is inferred for this redesigned gravitating apparatus. An independent calculation would need the action of the moving supports and a coherent erasure mechanism.

## An obstruction the elastic fit cannot tune away

With fixed initial areal radii a<b, fixed local emitted energy E and initial intershell mass m, the first receiver sees

$$
E_b^2=E^2\frac{b}{a}\frac{a-2m}{b-2m}.
$$

The derivative of the last ratio is $-2(b-a)/(b-2m)^2$. Stiffness affects the motion after launch, so it cannot eliminate this separation for an initially stationary outer receiver. [Lean](Return.lean) checks the cross-product inequality on scaled integers and [Z3](checks.smt2) checks the real inequalities. The two received energies are 0.111111111 and 0.110543065. A single center with symmetric acceptance requires half-width at least 0.000284023. A width .0003 accepts both and leaves a separate question about stored information.

For an exploratory outgoing mode, synchronize the two starting shells on the initial static slice. The initial outer proper arrival times differ by .03898294. Take an equal-width Gaussian of probability rms duration w and frequency separation $\Delta E/\hbar$. Under a common dilation λ of lengths and geometrized energies, use a physical duration λw. With ℏ=1 the overlap obeys

$$
|z|=\exp[-\Delta t^2/(8w^2)-\lambda^4 w^2\Delta E^2/2]
\le\exp[-\lambda^2|\Delta t\Delta E|/2].
$$

The largest overlaps are .89519 at λ=100 and .00001554 at λ=1000. [Bandwidth](bandwidth.csv) exposes the fractional spread. Broad envelopes can invalidate the thin-shell approximation, and a short positive-frequency pulse requires bandwidth small against its carrier energy. This estimate assumes a specific mode, time convention and record that survives. Unitary collection and return of the entire field could erase the distinction. It is not a universal lower bound on decoherence.
