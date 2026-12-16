# Identical traceless matter can hide an unstable relative mode

[Design](plan.md) · [Checks](check.py) · [Log](check.log) · [Parent background](../../LAW-0232/nonlinear.md)

**Independent matter challenge.** The observer is granted the entire homogeneous radiation history, both metric records, all single-clock dynamics and linear gravitational perturbations about the chosen solution. These data cannot fix the gradient sign of a relative perturbation if more than one velocity field can carry radiation on a site. This is an attack on inferring the matter action. It does not refute a calculation conditioned on exactly one radiation field on each leaf.

## Mechanism and information budget

Choose either outer metric g with signature −+++. Use only its inverse for contractions. Set X=−∂φ·∂φ/2, Y=−∂χ·∂χ/2 and Z=−∂φ·∂χ/2. Add no links or external matter. On this leaf replace the material Lagrangian by

    P = C[(X+Y)² + 4Z² + λ(XY−Z²)],     C>0.

The matter action integrates √−g P. At λ=0 this is the sum of the two independent radiation actions C X(φ±χ)²/2, with X(ψ)=−∂ψ·∂ψ/2. Compare this stable relative mode with λ=−4, at fixed C and background. Both choices add one independent field relative to a lone CX² leaf. Both conserve the two field shift currents. The new coupling λ is a free dimensionless material parameter. No charge is exchanged with the other leaf.

* P is homogeneous of degree two in inverse metric components. Its stress trace 4P−2(X P_X + Y P_Y + Z P_Z) vanishes identically, including off the homogeneous solution.
* For parallel gradients, XY−Z² and its first variations in fields and metric vanish. Thus even arbitrary homogeneous relative velocities fail to reveal λ. The two alternatives have identical homogeneous equations and stress. Setting χ=0 recovers the chosen CX² action for every φ and metric, including inhomogeneous configurations that remain in that sector. The parent radiation densities fix 3CX² on each leaf.
* On χ=0 the relative fluctuation δχ is invariant under linear coordinate changes because its background gradient is zero. The action is even in χ, so every mixed second variation between χ and the metric or φ vanishes. δχ has zero linear stress. In particular the lapse and shift constraints contain no linear δχ. Eliminating these constraints leaves the quadratic δχ block intact, even if the other constrained modes have their own problems. The relative fluctuation has no independent local gauge redundancy.
* In the field basis φ±χ each constituent can move even when their individual perturbations cancel in the total linear stress. A resolved constituent current or second-order gravitational reading is extra information. All purely adiabatic histories with exactly vanishing relative initial data remain indistinguishable.

## Quadratic test

In the local comoving frame let a be the leaf scale factor, τ its proper time, V=dφ/dτ and X=V²/2>0. Dropping δ on the perturbation, the quadratic relative action is

    S₂ = (C/2) ∫ dτ d³x a³ X [6 (dχ/dτ)² − (2+λ) |∇χ|²/a²].

The homogeneous shift equation gives a³V³ constant, so a²X is constant. In conformal time dη=dτ/a the full linear equation is χ″+(2+λ)k²χ/6=0 for comoving wavenumber k. This is exact along the radiation background, with no frozen-coefficient approximation. All λ have equal positive kinetic coefficient. The gradient coefficient at λ=−4 is negative. This produces a physical gradient instability, with unbounded growth rate in the formal continuum theory as k increases. At λ=−2 the spatial principal term disappears. At λ=4 the cone is luminal and at λ=10 it is wider than the chosen metric cone. Stability here refers to this relative mode alone.

At B=1 in the exact parent event, k=1 in the parent's μ units gives local frequency or growth rates .5773503 on L and .5756234 on R. Hub-coordinate rates are .5773499 and .5705042. The ratio to the local expansion rate on either leaf is about 30.896. A physical instability at that k requires a valid mode inside the actual matter and gravitational cutoffs. Negative quadratic gradient energy makes λ=−4 unacceptable if positive perturbative energy is a prior. It is a falsifying alternative to a **background-only** stability criterion, not a candidate stable completion.

## How to distinguish the rivals

Match χ=0 and a small relative velocity proportional to cos(kx) on an initial slice. Initial gradients of the two fields are collinear there, so the initial stress and field momenta match even for nonzero velocities. Use a test fluctuation sufficiently small for the quadratic approximation and solve any initial metric constraints consistently in both cases. Put u=kΔη/√3. Divide the displacement amplitude by the initial derivative with respect to u. The two responses are sin u and sinh u. At u=π/2 they read 1 and 2.30130. At π they read 0 and 11.54874. Equal homogeneous initial velocity alone (k=0) gives equal drift. The [deterministic replay](check.log) checks both nonzero gates by independent fourth-order integration at 512 and 1024 steps. No gate is guaranteed accessible across an arbitrary branch endpoint.

For an alternative readout let W and h be local time and spatial derivatives of χ. With the common clock rate V held fixed, the quadratic change in matter energy density is CV²[18W²−(2+λ)h²]/4. The fixed-rate comparison silently changes the clock charge. Holding its local charge density fixed instead requires δV=−[6W²−(2+λ)h²]/(6V) through quadratic order. The energy change becomes CV²[6W²+(2+λ)h²]/4. This exposes the same sign as the canonical relative Hamiltonian. It is a local comparison of states, not an assertion that a subvolume cannot exchange charge or that a full nonlinear metric perturbation has been computed. An exactly traceless total stress alone fails to distinguish the rivals.

A photon on the same leaf would traverse conformal coordinate length Δη in the test approximation. One gate therefore uses a local optical path √3/4 of the prepared mode wavelength. This requires a prepared spatial pattern, an optical phase or path reference and access to relative matter or resolved stress records. No shared clock with the other leaf is invoked. The evolution still uses background spacetime and the wavelength is supplied. Neither duration nor length is derived from order alone. An identical-record fundamental metric remains allowed.

## Restriction and checks

For one timelike scalar with first-derivative P(X,φ), exact tracelessness on an open X interval gives X P_X=2P and X P_XX=P_X there. Thus P_X+2X P_XX=3P_X. With P_X>0 the scalar's bare characteristic speed squared is 1/3. Merely fitting a trace at a single event does not give the differentiated identity. No extra relative mode is forced by this test. The number of independent matter velocities and full tracelessness assumption must be declared separately.

SymPy checks the polynomial identities and charge comparison. Z3 gives four exclusions and three explicit rational witnesses for the coefficient tests. The mode count and constraint reasoning are analytical. No empirical data, microscopic radiation theory, finite detector forecast or quantization of the unstable model is supplied. Run bash replay.sh using the parent Python dependencies.
