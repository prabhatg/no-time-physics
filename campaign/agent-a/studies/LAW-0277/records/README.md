# A neutral clock can be recovered while transverse lengths stay free

[Design](plan.md) · [Lean](Turns.lean) · [Axioms](Turns.log) · [Arb and Z3](read.py) · [Output](read.log)

**Independent measurement challenge.** A fixed total charge and a first harmonic can describe two durations differing by a factor of 1.51. Adding its partner line recovers the duration and one length in mass units. Even an exact charge then leaves the transverse aspect ratio free.

## What the observer can use

Consider the parent action in the nongravitating flat limit on a static rectangular three-torus with periodic fields, natural units and a homogeneous rotating state. Use λ=v=g=m=1 and h=1/2, s=0 and X=R² in units of m². Then ω²=m²+hX and Q=XωL₁L₂L₃. Supply the positive integrated charge Q=10⁹ from preparation, without measuring local density or any side length. An exactly fixed quantum charge provides no absolute global U(1) phase pointer. Use neutral oscillations of the radial modulus and charge density instead. This is a classical linear probe experiment. Quantization, shot noise and quantum readout fidelity are open.

The observer closes the gate on N=32 directed cycles of the homogeneous radial oscillator. Read two separately tagged neutral quadratures for each excited standing wave at an antinode. They retain winding counts and fractional turns from the common reset. Assume phase-coherent preparation in separate channels or matched copies and the ability to select the fundamental along one chosen axis. Frequencies are measured relative to that gate. Preparing a global mode and counting the total charge can take much longer than the gate, particularly on the long third axis here. These are supplied resources. No signal crosses that long axis during the reading. Missed cycles, zero signal, unresolved modes, coupling to other fields or ambiguous axis assignments invalidate the test. No physical sensor coupling to this dark sector has been derived.

## Derivation and inversion

For zero-mean harmonic perturbations r=δR, p=Rδθ the canonical linear equations are

    r̈ + (k²+2hX)r − 2ω ṗ = 0
    p̈ + k²p + 2ω ṙ = 0.

The neutral s mode decouples. The homogeneous nonzero mode has δQ=0 and squared gap M²=4ω²+2hX. The zero mode is a global phase change. Let q=k²/M², k=2π/L₁, d=2hX/M². The two mixed squared frequencies in units of M² are

    l,u = q+1/2 ∓ √(1/4+(1−d)q).

Only the gapped mode of this pair is used at k=0. At nonzero k measure A=N√l and C=N√u. Using their sum and product after squaring gives

    q=(l+u−1)/2,    d=lu/q−q,
    mT/(2π)=N√(1−3d)/2,    mL₁/(2π)=√((1−3d)/q)/2.

The elapsed time formula uses a gate of exactly N cycles. Uncertainty below applies to the two readouts at that ideal gate. Actual stop-time jitter would require an additional error budget for the duration. Lean checks the doublet identities, uniqueness of q and d for q>0, the mass identity and volume invariance under the shape change. Z3 checks the zero and nonzero branches, uniqueness of d with fixed q and a reversed orientation example. The linearization and interpretation are analytical.

## Matching records and independent tests

| State | X | q | mT/(2π) | mL₁/(2π) | Lower A | Held-out C |
|---|---:|---:|---:|---:|---:|---:|
| Threshold | 1 | .25 | 12.094863 | .755929 | 8.382220 | 38.284963 |
| Denser | 4 | .202625 | 8 | .555385 | 8.382220 | 36.996134 |

At fixed l solve q=l−d/2+√(d²+4l(1−d))/2. Take L₂=L₁ and L₃=Q/(XωL₁²) for each state. This constructs the match analytically. The upper reading differs by 1.288829 turns. For the first state, allowing any second pair sharing the same rounded data within ±.001 turn error per instrument gives ±.002 comparison width. Arb encloses mT/(2π) in [12.08015,12.109549] and mL₁/(2π) in [.754870,.756985]. The enclosures allow X below threshold as a conservative relaxation. At X=1 the free s mode is marginal. The ideal experiment takes the invariant s=0 subspace and vanishing probe energy. It establishes no nonlinear stability or viable cosmology.

**Independent length test.** Leave X, the gate, and L₁ fixed. Double L₂ and halve L₃. Charge and every axial reading are unchanged. The transverse fundamental along axis two has q/4, giving A₂=3.435619 instead of 8.382220. The extra record requires a second direction, mode identification and preparation. A cubic-box assumption would remove this rival by imposing shape. Known h and m plus the paired lines recover X and hence the volume from Q, even though that volume alone cannot fix its shape.

**Remaining scale.** Simultaneously multiply m, v, R and all frequencies by a positive factor and divide T and all lengths by it. Both neutral records and Q are invariant. A mass standard and the spatial kinetic term with known speed are background inputs. The charge is conserved and cannot itself count elapsed time. Nothing here rules out a fundamental metric reproducing all records.
