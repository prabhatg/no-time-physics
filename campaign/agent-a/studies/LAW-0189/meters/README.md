# A neutral beat and a magnetic ruler

**The moving beat fails as a precision clock. The static magnetic reader recovers every tested squared distance under a cubic assumption.** One nearly unit speed estimate hides a second, substantially different estimate on the same records. A small box, mixed levels and a change of holonomy each give independent reasons to withhold a shared-speed claim. Neither instrument fixes an absolute unit or an origin for the metric.

[Design](protocol.md) · [New-stream extension](extend.md) · [Analytic control](analytic.log) · [Clock](clock16.log) · [Ruler](ruler16.log) · [Pilot clock](clock.log) · [Pilot ruler](ruler.log)

Use the positive face kernel with two unit-charge flavors, m=.1, h=.25, and the fine Wilson action at β=2. Both devices read the same 6³×16 production streams, first 32 saved fields per start, using the common sea and the new holonomy proposals. The ruler uses the first four of these fields. Keep starts separate. The original 6³×12 pilot uses the earlier LAW-0187 fields. The new streams became available after the pilot ruler score. The pilot and shared runs differ in preparation and updates as well as period, so their difference is not a measurement of thermal contamination alone.

## Time

### A falsifiable frequency comparison

Take a neutral pair of distinguishable flavors at total momentum (P,0,0). In the free control its constituents have momenta (P/2,±r,0). Compare r=0 and r=2π/L at rest and at P=4π/L. Write a,b for the high and low rest energies and h,l for their moving values. A superposition at fixed total momentum produces a relative phase (h−l)t in real time if both levels are coherent and isolated. Test the beat ratio B=(h−l)/(a−b). A common quadratic dispersion increment, even with unknown spatial calibration, predicts B₀=(a+b)/(h+l). In fact

$$
\frac{B}{B_0}-1
=\frac{(h^2-a^2)-(l^2-b^2)}{a^2-b^2}.
$$

This tests an equality of increments at the same momentum. It is independent of a common multiplicative tick calibration. It is **not** a derivation of moving proper time. The two levels at equal momentum generally have different group velocities. An actual transported clock would require a localized preparation, coherence through readout, and a prescription for comparing records along a trajectory. No such apparatus or real-time continuation is extracted from these moments.

### A strict finite-momentum error in the free control

For the equal-axis face stencil the constituent energy satisfies

$$
\cosh E(k)+2=3.02/\prod_i(1-\tfrac23\sin^2(k_i/2)).
$$

Let u be minus the log of the product. The squared two-body energy at equal sharing is F(u)=4E². Exciting the transverse momentum adds a positive shift to u independently of the shift from longitudinal motion. With c=cosh E and s=sinh E,

$$
F'(u)=8E(c+2)/s,\quad
\frac{d}{dE}[E(c+2)/s]=\frac{(c+2)s-E(1+2c)}{s^2}.
$$

The numerator vanishes at zero and its derivative is 2s(s−E)>0 for E>0. Thus F is strictly convex. The longitudinal increment increases when the transverse momentum is excited. The beat defect is strictly positive for both nonzero shifts. This holds for equal sharing and transverse internal motion. The [enumeration](clock.py) checks that these states minimize the selected free shells over x and z momenta at each listed L. It does not establish a bound state.

At L=6 the two apparent speeds, square roots of the increments divided by |P|, are .9998915 and 1.005473. **Both** lie within 1% of one. B=.4990884 against B₀=.4935624 misses by 1.1196%. At L=8 the defect is .3966%, falling to .00331% at L=32. Here P and r both decrease with box size. This is a finite-momentum counterexample to treating separately successful speed comparisons as a precision clock. It does not rule out common infrared behavior. The fine Wilson low photon branch 4 asinh(sin(P/4))/P gives .91905 at L=6 and .99680 at L=32. That known free lattice curvature is substantial at the first momentum.

### The half-twist trap

For odd total label one, equal sharing is unavailable on the periodic momentum grid. Shift the two constituent momenta oppositely by half a momentum unit, corresponding to the same π twist on both charged flavors before conjugation. At L=6 the periodic rest and lowest moving energies are .399336 and 1.265619. In the twisted sector both are 1.120785. Opposite half-labels at rest and equal half-labels in motion have identical free constituent energies. The two same-sector estimates of c² are 1.31524 and zero. Combining the periodic rest with twisted motion instead gives **1.00006**.

A uniform flat connection changes spatial holonomy without changing a single contractible magnetic face read by the ruler below. The crossed estimate can calibrate a dispersion at selected constituent momenta. It does not compare one clock in one finite-volume state. In the interacting case a valence-only change retains the old sea and is an additional prescription. A translation of the integrated holonomy variable with all weights and observables moved consistently is a change of integration variable.

### Reading the interacting histories

[The reader](read.cpp) solves for G from a random coarse source o using the common scalar operator. Use a local mixed neutral source. At a sink x let y=x±j e₂ and retain the line transporter U(x,y) along that directed path, including long paths. Sum over all x on a slice and j=0,…,L−1, averaging the two signs. The reading is the sum of

$$
\cos(P(x_1-o_1))\cos(rj)
\operatorname{Re}[\overline{G(x,o)}\,U(x,y)G(y,o)] .
$$

The link phases cancel the endpoint transformation of the propagators. In the free case the j sum selects transverse labels ±r. The x sum fixes total momentum up to sign. The two residual momentum sums include higher levels. [The code](clock.py) compares every free lag against the independent momentum sum of periodic scalar lines including both windings, absolute tolerance 2×10⁻⁹. The interacting insertion is a cross-correlation with a local source. Its spectral coefficients need not all be positive.

Average opposite lags, then estimate each energy as acosh[(C(t−1)+C(t+1))/(2C(t))]. Reject nonpositive or nondecreasing triplets and invalid coshes. No windings are removed. At both periods the listed central values and block deletions have finite readings. The shared results are below. Errors use four delete-eight blocks per start. They are diagnostic and supply no simultaneous intervals.

| Start, center | Lower c² | Higher c² | B | B₀ | B/B₀−1 |
|---|---|---|---|---|---|
| Free, 2 | 1.245 | 1.401 | .559 | .507 | .101 |
| Free, 3 | 1.133 | 1.303 | .550 | .483 | .139 |
| Cold, 2 | 1.422 | 1.366 | .730 | .787 | −.073 ± .137 |
| Cold, 3 | .995 | 1.494 | 1.521 | .768 | .980 ± .328 |
| Hot, 2 | 1.383 | 1.348 | .734 | .798 | −.080 ± .213 |
| Hot, 3 | .977 | 1.296 | 2.282 | .799 | 1.858 ± 1.500 |

At cold center 3 a lower c² of .995 ± .105 might look convincing in isolation. The upper value is 1.494 ± .047. The large window dependence and the free failures already invalidate this as a precision extraction. The interacting signal establishes neither a velocity split of isolated particles nor a common limiting speed.

In the logs, four-element lists follow rest low, rest high, moving low, moving high. The C rows give four lags for each in turn. Compare opposite unaveraged lag-2 readings before symmetrization. In the shared sample all eight differences are below 1.7 nominal standard errors in absolute value. The pilot hot moving lower channel instead gives 3.215×10⁻⁵ ±4.24×10⁻⁶, a failed null that the shared run does not reproduce. Reflection about the source slice reverses the signs of all differences and preserves the equilibrium weight. The null follows for the reflection-symmetric state. Neither pilot simulation bias nor a supplied Euclidean time axis generates a thermodynamic arrow.

## Distance

### A reader with no clock input

At a single spatial slice, form coarse U(1) link products on pairs of fine links. Each coarse spatial cube x supplies one bundle of three outward positive-face phases. A phase is the angle of the oriented plaquette enclosing a 2×2 fine patch, without taking a logarithmic field-strength average. Shuffle cube labels and separately shuffle the three positive faces at each cube. No neighboring IDs, global axis labels, coordinates or clock readings enter the decoder. Bundle membership, orientation convention and repeated face identities are supplied. Repeated records come from separate gauge configurations at the same spatial labels, not a temporal sequence of a propagating ruler.

Every link cancels in the product around a cube. Thus the product of the three outgoing phases exponentiated equals that of the three incoming faces. Each incoming face is an outgoing face at the predecessor cube. [Search](search.cpp) tests every unordered triple of the 648 faces except the target's own triple. A candidate must match modulo 2π in every record. Error bounded in absolute angle by ε on each face implies a residual at most 6ε. Use this threshold plus 10⁻¹¹ for rounding. Circular bins only accelerate comparisons. Any unresolved bundle causes abstention. Require every recovered face exactly once as incoming and every vertex to have three predecessors.

[Geometry recovery](ruler.py) uses directed two-step paths. On this cubic torus two steps in one direction have one ordering. Two distinct directions have two orderings with the same endpoints. The first case identifies consecutive parallel edges, the second identifies opposite edges of a square. Close these equivalences to recover three edge families. Delete each family in turn. Connected components are layers and their quotient a cycle. Sum the squared shortest cycle offsets for the three families. The decoded lengths are relative Euclidean lengths in coarse units. They are distinct from sums of edge counts on a diagonal.

| T=16 reading | Unique predecessor triples cold / hot | Outcome |
|---|---|---|
| One exact | 216 / 216 | Exact |
| One noisy | 0 / 0 | Abstain |
| Two noisy | 28 / 25 | Abstain |
| Four noisy | 216 / 216 | Exact |
| Four noisy with random reassignment of faces to bundles | 0 / 0 | Reject |

Noise here is independent uniform angular error bounded by 10⁻⁴. Exact means zero adjacency errors and **46,656 of 46,656** ordered squared lengths correct per start, including coincidences. The pilot also passes with one exact or four noisy records. These trials do not prove uniqueness for arbitrary fields. In the trivial connection every triple matches and orientation recovery fails. Photons need not propagate for this construction. It uses the kinematics of compact Abelian flux conservation.

Even perfect graph recovery leaves an orthogonality postulate. A dormant shear g₁₂=.5 leaves axis edge lengths one, while (1,±1,0) have squared lengths 3 and 1 instead of 2. Flux closure alone cannot exclude it. Nor can it detect the flat holonomy above, determine the spacing, or identify the slice as physical space without a prior split. A fundamental spacetime with the same records survives.

## Scope and replay

The [LAW-0188](../../LAW-0188/meters/README.md) failures stand separately. At 512 events in 3+1 the single-scale chain clock missed the longer target by 30.98% RMS at both rapidities. The short count clock had population RMS 38.88%. A transverse offset forced a 25% excess even for the continuum smallest enclosing duration. Unknown density and order reversal remained obstructions. A cubic face bundle is additional information absent from that test.

Run `bash meters/replay.sh` from LAW-0189 with the parent packages, g++, and Lean 4.19. The script takes the current raw stream directory as optional first argument. Without the shared streams it regenerates the two needed prefixes using the parent generator. An optional second argument naming the LAW-0187 raw stream directory adds the T=12 pilot. The clock and flux input digests refer to regenerated conditional readings. [Lean](Meters.lean) checks eight identities or implications including the beat, derivative, cube and noise reductions. [Z3](checks.py) checks eight implications and witnesses. They do not certify spectral isolation, the simulation, the graph algorithm, or emergence.
