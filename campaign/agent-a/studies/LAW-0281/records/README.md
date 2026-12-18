# How much geometry can a spin spectrum carry?

**Independent observer audit.** Two nonisometric Euclidean geometries have exactly the same squared Dirac eigenvalues with multiplicities. One local multiplication probe separates them. A separate thermal-axis example tests a clock and ruler in the low-energy continuation. Both require records beyond spectral counts.

[Predeclared tests](design.md) · [Exact enumeration, Arb and Z3](observer.py) · [Output](observer.log) · [Lean](Observer.lean) · [Axioms](Observer.log)

## Same spectral action, different geometry

Use the construction of [Conway and Sloane as studied by Cerviño and Hein](https://arxiv.org/abs/0910.2127). Here a small special case admits a self-contained certificate. For q=±3 take the rows of

    T(q) = [ q  1  1  1 ]
           [-1  q  1 -1 ]
           [-1 -1  q  1 ]
           [-1  1 -1  q ]

as reciprocal momentum generators, scaling columns by 1, √2, √3, 2. Take the direct torus dual with periods defined by p·x in 2πℤ. Use a common momentum unit, flat connections and periodic spin structure. The squared Dirac levels are weighted squared norms of integer row combinations, each with four components. A common constant squared mass may be added. The volumes match because T Tᵀ=12 I for both signs.

Before scaling the columns, each lattice contains 12ℤ⁴. Enumerate all row coefficients modulo 12 and reduce the resulting lattice vectors modulo 12. There are 144 residues on each side. Group by independent coordinate reflections, using min(r,12−r) in each position. The complete two dictionaries coincide, with 73 keys. Thus each residue can be paired with a residue on the other side by coordinate signs. On a single coordinate, if y=e x+12a with e=±1, send the translate x+12k to y+12(e k−a). This bijection preserves each coordinate square (Lean, lift and invertLift). It covers all integers, so the **entire** spectrum agrees. Every defined trace of the common spectral function and any common volume subtraction agree too.

Yet the two shortest nonzero shells have weighted norms squared 18 and 26, each just one line up to sign. Their absolute inner product is **2 versus 4**. An isometry of flat tori would lift to an affine isometry of the covering spaces and hence an orthogonal map of reciprocal lattices, which cannot change this number. The enumeration through 52 is exhaustive because a row combination with coefficient vector n has squared norm at least 12 |n|². Even the angle between these two selected momentum lines differs despite agreement on every shell count.

**Discriminator.** Excite a shell-26 spinor plane wave and apply a fixed external scalar multiplication by a shell-18 cosine. In the unperturbed basis the two output waves have squared momenta 44±2|p·k|. The outcomes are {40,48} versus {36,52}, independent of orientation signs. An equal-amplitude cosine gives half the conditional power to each sideband. A constant source leaves 26 unchanged. Even a single resolved sideband separates the alternatives at ±.25. The intervals are disjoint by Z3. This probe uses pointwise multiplication and tagged shell access. Simultaneous gauge transformation of states and apparatus would give no such observation. These are Euclidean mode tests suitable for a simulator, with no real-time interpretation assumed on the skew torus. Local manipulation still costs a prepared grating over the sample and a mode analyzer. The result concerns the unlabelled spectrum, leaving richer operator data and dynamics open.

## Time and distance are separate in the instrument

Consider instead an orthogonal Euclidean torus. In units ℏ=c=1 use m times the four circumferences equal to (12,8,10,14) for a calibrated probe mass m≪Λ. The first two spin directions are antiperiodic and the others periodic. Let the first be thermal. Swapping the first two lengths preserves the unperturbed spectrum by relabeling the two half-integer Fourier indices. This pair is isometric as an unmarked Euclidean torus. Its purpose is to isolate the extra choice of which cycle carries inverse temperature β and which is spatial L. β is **not** the elapsed interval T.

Choose the standard low-energy free massive Lorentzian continuation and ideal coherent preparation. Tag a positive-energy mode and excite a particle and a hole in the corresponding filled negative mode. They cost 2E with no net charge. A Ramsey protocol compares the ground and pair branches, conditioning on preparation of the specified occupations. The external pulses supply the missing energy. Read both phase quadratures and retain full turn counts at common launch and stop gates. The phase law follows from E²=m²+k². Thermal mixing, failed launches, damping and pulse overhead are omitted. This is a kinematic precision target per prepared sample and does not predict a detection efficiency.

* **Clock.** Use a spatial π holonomy of a unit charge to cancel the antiperiodic sign, allowing zero spatial momentum. The rest record H=mT/π fixes mT independently of L. With H=10 to ±.001 turn, |mT−10π|<.00315. Both thermal-axis choices can give this same reading.
* **Ruler.** With the twist removed, the lowest axial absolute momentum is π/L. A separate record F=H√(1+π²/(mL)²) determines mL=π/√((F/H)²−1). At F=10.743428544 the Arb box gives |mL−8|<.012. The swapped choice gives 10.337015621 at the same H, separated by .406413 turn. Thus an externally tagged experiment distinguishes two assignments that the unperturbed spectrum alone leaves equivalent.
* **Held out.** For the next odd momentum 3π/L, G²=9F²−8H² (Lean, odd). The target 15.452873904 turns lies inside a prediction interval with radius <.012. Without mode identification, mL=24 at third harmonic fits F exactly. Measuring the next adjacent harmonic splits that rival from the target by 3.501438 turns. Z3 excludes every larger odd-index assignment at the stated precision if adjacency is tracked. Without adjacency, tripling both indices defeats that check.
* **Winding.** Retaining only endpoint phases admits an extra 347525 turns of H even at known mL=8. The errors of F and G modulo one are below .00047 turn. The candidate was located numerically and the residuals checked by Arb.

The duration requires recorded phase, a supplied energy law, preparation, winding and endpoints. The length additionally requires a labeled cycle, boundary control and a mode assignment. Transforming m→m/r, (T,L,β)→r(T,L,β) preserves all these dimensionless readings. A matching fundamental metric remains possible.

Run `bash replay.sh` with the parent environment. Eight Lean declarations verify coordinate lifts, polarization and inverse identities. Three Z3 exclusions and two witnesses apply to the reduced constraints. The shell and orbit checks use exhaustive integer arithmetic. The interpretation of the spinor, source and real-time continuation is analytical.
