# Equal spectra and different arms in an open atomic chain

[Free mirrors, clock control and tagged estimates](free-arm.md)

[Design](plan.md) · [Second challenge](extension.md) · [Calculation](arm.py) · [Log](arm.log) · [Lean](Arm.lean) · [Replay](replay.sh)

**The same labeled mechanical dynamics and all phase-blind strain strengths fix a dimensionless timing record but allow four light travel times.** Two further specimens even match the static optical baseline and its fractional compliance while their driven radar response differs. These are finite model counterexamples. They challenge the use of the [previous spectral reconstruction](../../LAW-0242/transfer.md) without information about equilibrium structure. I received that reconstruction and the atomistic question and derived the following examples separately.

## Information and model

Use a free line of four particles with mass matrix M=diag(3,4,3,4), equilibrium positions X in the center of mass frame and deviations u. Define D by (Du)ᵢ=uᵢ₊₁−uᵢ. Take K=12 DᵀD in mechanical units, so the potential at positions r is 6‖D(r−X)‖². All rest separations must be positive. Classify the lines using the bulk alternating-mass harmonic chain with the same springs. At squared frequency q its bands obey (24−3q)(24−4q)=576 cos²(k/2) for cell phase k, giving [0,6] and [8,14] in q for a periodic chain. The finite free case requires some care with that terminology.

Calibration supplies the complete labeled M and K, weak linear displacement and force transfer in the mechanical frame, and the three absolute linear line weights under homogeneous dilation. Input intensities and efficiencies are known. The mechanical calibration uses displacement *changes* and time signals with separately calibrated lags. Orientation and species order are known. No absolute atom positions, bond charges, coherent mechanical phase relative to the gravitational drive, finite-wave-vector spatial scattering or unstated crystal cell lengths are supplied. A synchronized calibration that itself ranges the sample goes beyond these inputs. Spring rest lengths are independent positive parameters. Imposing a common microscopic pair potential with a unique minimum for all three bonds or measuring the crystal structure excludes these rivals. They apply to a finite basis with possibly inequivalent bonds, without a claim about a particular chemical material.

Three nontranslational eigenvectors v satisfying Kv=qMv and their M norms squared are

| q | v | vᵀMv |
|---:|---|---:|
| 2 | (−6,−3,2,6) | 300 |
| 7 | (16,−12,−12,9) | 2100 |
| 12 | (−1,2,−3,1) | 50 |

The 7 mode has zero middle-bond motion and lies in the periodic gap. Thus use 2 as the acoustic-band line, 12 as the optical-band line and 7 as an extra finite-chain mode. The translational mode carries zero dilation strength. In the elastic, long-wavelength linear sector the perturbing elastic energy is f XᵀK u, where f is a small common fractional scale perturbation. The corresponding line weights b_j=Ω_j² (v_jᵀMX)²/(v_jᵀMv_j) follow from harmonic quantization. This assumes the coordinates and spring energy of the specified model. No electric dipole interaction or independent phonon charge was added.

Write X=a v₂ + b v₇ + c v₁₂. Then

    DX = (3a−28b+3c, 5a−5c, 4a+21b+4c),
    L = 12a−7b+2c,
    B = XᵀKX = 600a²+14700b²+600c²,
    I = XᵀMX = 300a²+2100b²+50c².

The three summands of B are precisely the measured strengths. Their Jacobian in a,b,c is diagonal and of full rank when all three are nonzero. This local rank does not remove discrete sign ambiguity. Orientation and ordering imply a>0 since v₂ and X are strictly increasing and both are centered. Knowing the absolute strengths gives |a|, |b|, |c|. Choose a=1, b=σ/20 and c=τ/4 with σ,τ independently ±1. All four pass ordering. They give B=2697/4, I=2467/8, the same static end displacement per unit pair force 3/12, and the same entire matrix (K−qM)⁻¹ wherever defined. This is stronger than agreement of the eigenfrequencies alone.

## Timing trial

On a separate preparation let a small paired impulse (−1,1,0,0) in units of the kick leave the body at zero displacement. Supply equal opposite momentum to conserve net momentum. An actuator pays the kinetic energy. Record the first nontrivial extremum of the relative velocity of the last two atoms, scaled by the kick. The mode Green function gives

    h(t) = [cos(√2 t) − 7 cos(√7 t) + 6 cos(√12 t)]/25.

An [Arb interval test](arm.log) bounds h″<0 from 0 to .1, h′<0 on [.1,.6], then h″>0 to .63, with strictly opposite h′ signs at .62092127384 and .62092127385. Continuity and monotonicity establish the first turn. Eight matrix exponential checks reproduce the transfer directly. This feature is a minimum of relative velocity, **not a causal front**. The nearest-neighbor nonrelativistic equations have instantaneous small tails. A relativistic embedding and physical pickup require further tests.

A separate slow-mode clock prepared at launch sees .13975638847 periods at the turn. In the ideal protocol it emits equally spaced marks at eighth-period crossings, excluding the start. A prepared counter and an extremum trigger report exactly one intervening mark, with margin about .01475 period to the nearest boundary. No complete period passes. The trigger assumes a relative velocity pickup of negligible backreaction and known latency. The dimensionless prediction is invariant under a common time-unit change. Turning the record into a duration uses the clock preparation, rate, comparator subdivisions and Hamiltonian time. No derivation of absolute time from order follows.

## Spatial trial

For a second preparation place calibrated pointlike emission and reflection ports at particles 1 and 4. Take an arbitrarily weak light beam in vacuum with speed C=1000 mechanical length units per time unit. This is a supplied null propagation law. In equilibrium the round-trip durations are 2L/C. Allowed L are 11.15, 11.85, 12.15 and 12.85. The corresponding echo times are separated even with .25% relative errors on both readings of any pair, verified by Z3. A single signed calibration of the mode 7 projection leaves the sign of mode 12 unknown. A microscope or one accurate echo can distinguish these four. A known static **fractional** endpoint compliance J=(1/4)/L² would already yield L. It uses a stronger calibration than a displacement compliance.

For a stronger test take b=σ/14, c=σ/4 and a=1. Now L=12, B=1425/2 and I=17575/56 for both signs. Fractional compliance and all three absolute weights agree. The first bond is 4.25 or 1.75, giving different internal echo times. An unmeasured optical length inside a common external envelope is therefore still ambiguous.

## Can a new response break the degeneracy?

Use a homogeneous weak tide f=ε cos(√q t) at q=6 in the finite model, phase oriented so reflection is at its crest. Take the particular solution with zero free transients. The physical displacement per ε at the crest is −q(K−qM)⁻¹MX, the coordinate displacement is U=−X−q(K−qM)⁻¹MX. For e=(−1,0,0,1), define

    R(q) = eᵀ (K−qM)⁻¹MX/L,        L R(6) = −3a−7b+c/3.

With a, L and L R(6) known the two remaining equations in b and c have nonzero determinant. For these candidates R(6) is always negative, so even calibrated mechanical intensity at this frequency suffices. Absolute strengths cannot be replaced by frequency data when making this inference.

A physical radar test also includes motion of the emitter. In the conformal metric (1+f)²(−C²dt²+dx²), integrate the two null rays. At first order the mirror is displaced by ε U₄ at the crest and the emitter by ε U₁ cos(w) at the two ends, w=√q L/C. The emitter’s ideal proper time integrates (1+f)dt at this order. Thus the fractional round-trip slope per ε is

    Y = sinc(w) + [U₄−U₁ cos(w)]/L
      = sinc(w)−1−qR(q)+[1−cos(w)]U₁/L.

I added the moving-emitter term after the initial fixed-emitter check. The displayed log uses the corrected response and verifies both expressions. For the equal-baseline pair Y=1.291685 versus 1.707811. Relative 1% slope envelopes are disjoint for both of these, and for every pair within the first four specimens. The test has explicitly gained an incident amplitude calibration and a drive. Nominal targets require that precision on the **tiny perturbation**, not on the full arm. A universal cold line with unknown phase and strength need not allow this measurement. A complete driven solution also needs the controller and transient history. Distinct samples are prepared at rest for the impulse test.

Both holdouts are noiseless small-signal predictions conditional on one valid launch, prepared ports, lossless delivery, negligible pickup loading and no false, revoked or unresolved records. Their ideal decision probability under the bounded errors above is one for the specified finite candidates. With independent delivery fraction p and the same bounds, correct per preparation becomes p, missing 1−p. Neither p nor a physical event rate is estimated. Unresolved deliveries, return backaction, phase jitter or thermal populations would require extra calibration. Geometric time, speed and positions are inputs in this dynamics. Endpoints can read an ordered interval and a round trip, but a fundamental metric with the same records is fully compatible.

Run [replay.sh](replay.sh) from the parent environment, optionally with `--skip-lean`. Eight Lean results check polynomial identities, orientation, positivity, rank, a crossing implication and inequality algebra. Z3 checks four exclusions and three examples. SymPy verifies exact matrix, impulse and equilibrium identities. Arb checks the first-turn and finite-response enclosures. The physical readout and model interpretation are analytical assumptions.
