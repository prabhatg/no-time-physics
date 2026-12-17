# Two orders of emission and one moving pair

**Certified finite result.** Removing the capacitor and keeping the extra excitation sector still gives a gap 1.443–2.993 times the target. All sixteen field-only cases fail, including eight passes on speed. The failure persists with the same excitation budget imposed at separation. [Weak-coupling bound](weak.md) explains why adding more photon sectors alone cannot be a universal repair.

[Protocol](../protocol.md) · [Extension](extension.md) · [Checked energies](levels.txt) · [Scores](scores.csv) · [Summary](summary.log) · [Boost](Boost.lean) · [Reproduce](replay.sh)

| Highest X | Capacitor | Vertex | h | Speed passes | Gap passes | Gap ratio, outward |
|---:|---|---|---|---:|---:|---:|
|1|yes|point|¼,½|8/16|0/16|1.463–3.204|
|1|no|point|¼,½|8/16|0/16|1.420–3.383|
|3|yes|point|¼,½|4/16|0/16|1.481–3.274|
|3|no|point|¼,½|8/16|0/16|1.443–2.993|
|3|no|weighted|¼,½|14/16|0/16|1.017–1.931|
|3|no|point|1/16|8/8|0/8|1.415–1.479|
|3|no|weighted|1/16|8/8|5/8|1.0008–1.0253|

## Exact model

Use two distinguishable particles carrying opposite external charge labels, each with levels g,e. There are L sites on a ring with pitch a=2π/W. A momentum index j means Wj/L modulo W. Every particle and the single transverse oscillator have the [same face-center line](../../LAW-0193/recoil/README.md), rounded down on a 10⁻¹⁰ grid,

    cosh(a w(p)) = 3(cosh(a)+2)/(2+cos(ap)) − 2 .

Here w(0)=1. The finite transverse rest gap is supplied. Add offsets d_g,d_e independently of momentum. The only normalization targets are the two isolated *dressed* energies at rest, both 1 to the checked tolerance. The second internal label need not cost more at rest. With the capacitor retain the earlier attractive diagonal-in-position potential −2h² at coincidence in every internal sector. Without it the only interaction is through the propagating oscillator. Its linear transition on either emitter is

    |s,i⟩ → |1−s,i−q⟩ plus one q photon,
    amplitude −h f(i,i−q) √(n_q+1)/√L ,

and its Hermitian reverse. The equal signs on the two emitters follow the parent convention. This is a transition dipole model. It conserves both particle numbers. It supplies neither local electrodynamics nor antiparticle production. The point rule has f=1. The later weighted rule takes f(i,j)=b(i)b(j) with b(i)=floor(10⁵ w(i)^(-1/4))/10⁵, via integer roots. This spatially nonlocal transition needs an independent gauge completion.

Define X as the photon count plus the number of excited particles. In the odd sector X≤3 use eg and ge with zero or two photons, gg with one or three, and ee with one. X=1 retains eg, ge at zero and gg at one. At X≤3 either member of eg can emit first. The gg intermediate and the ee intermediate both contribute, with opposite choices of emitter. Eliminating the photon space Q produces the energy-dependent resolvent H_PQ(E+i0−H_QQ)⁻¹H_QP on the zero-photon space P. This is the retarded elimination of the same moving oscillator with recoil. The flip g→e with emission is distinct from the negative-frequency charged line in the [bubble control](../toy/README.md).

## What is measured

The threshold T(P) is the minimum over all partitions of the independently dressed odd and even charge energies. The private clouds have X≤3 and X≤2 respectively in the enlarged calculation. At the earlier cutoff they have X≤1 and X=0. Each charged rest energy is the minimum of its line. An additional free oscillator costs at least one, placing the two-independent-charge plus escaping oscillator channel above T at both measured momenta. This does not bound a channel with a separate interacting even composite. These are finite reference energies. No scattering limit or local-source residue is assumed.

**Cutoff control.** Giving two separate clouds their own budgets can spend five excitations. Repeat with private oscillators and a *total* X≤3. At the minimizing independent partition check that restricted problem directly. On all other partitions restriction can only raise the energy, hence their independent minima supply lower bounds. Combining these bounds with the checked trial partition encloses the true minimum. Use this version's own rest edge in the target. No gate changes in 96 comparisons.

For paired energies E at P=0,2 use

    score = (T(2)−E(2)) / (√8−√(E(0)²+4)) .

Replacing 8 by T(0)²+4 leaves the decisions unchanged. Compare max/min−1 of √(E(2)²−E(0)²)/2 on both charges, pair and free oscillator to 1%. This is a finite dispersion slope. No infinite-momentum speed or group velocity is inferred.

## Certificates

[Grid](grid.py) reuses the [directed trigonometric checks](trig.py) from LAW-0193, with the same remainder argument. [Floating proposals](solve.cpp) and [private clusters](cluster.inc) solve positive fixed-point equations. They stream integer witnesses to the [separate checker](check.cpp) on every run. No solver tolerance is trusted. In a fixed momentum block multiply each occupation amplitude by √(Lⁿ ∏ n_q!). The transformed row has incoming terms h f n_q from one fewer photon, h f/L from one more and κ/L from all redistributions of relative momentum at the same photon list. The checker enumerates both choices of charge, all photon multisets, every recoil and both changes of occupation. It defines the witness by sorted photons and the exchange-symmetric representative. Exchanging the two charges sends omitted ge rows to eg and preserves the Hamiltonian. No assertion that the ground state is unique is needed. Strict positivity and a common nonnegative shift of −H give the two Perron bounds, even for reducible blocks.

At energy scale S=10¹⁰ and tolerance 100 ticks, it compares every row of (H−E)v with ±100 v/S by clearing 16LS. Each amplitude is at most 8.5×10²¹ after conversion to common units. Diagonal magnitudes are ≤102 and offsets ≤1. Off-diagonal absolute row sums are at most 1+2(3+1)/2=5. All scaled expressions fit signed 128 bits, including the energy comparison. A corrupted positive witness must be rejected. [Script](run.py) regenerates vectors transiently. Each levels.txt line lists W,L,1/h, enlarged flag, weighted flag, both offsets, tolerance, even and odd energy arrays through half the zone, then for the enlarged cases two restricted (index,energy) pairs. Last come paired energies at 0,2 without and, where tested, with capacitor. All Lo/Hi columns in [score output](scores.csv) use S, including dimensionless ratios. [Scoring](score.py) uses integer square roots and directed division.

## Boost and where closure fails

Let x_j=a(j−(L−1)/2), a count of directed steps relative to the middle of a cut ring. For each one-body hop hᵢⱼ from Fourier transforming the checked line, put half its energy at each endpoint, including both halves for on-site terms. Assign the contact and point flip to their site. For the weighted vertex use the photon site, with each matter leg smeared by b. Compress these densities to the excitation space on the full ring before selecting momentum. Thus H=Σρⱼ and K=Σxⱼρⱼ at the chosen origin of Hamiltonian time. Equivalently each free term contributes {x,w}/2, and an interaction at j contributes xⱼ times its density. [Ledger](../ledger.py) checks every hop weight and first moment. A one-particle density has norm ≤20+1 by the endpoint anticommutator. There are at most five objects, with at most two offsets. The contact costs ≤1 and the projected two-emitter flip ≤4h√3. Thus both ‖ρⱼ‖ and ‖H‖ are below 107 using the corresponding global kinetic and emission bounds. For the global flip use the photon-number estimate in [weak.md](weak.md).

**Proved finite algebra and certified bounds.** [Lean](Boost.lean) proves moment linearity and the diagonal commutator cancellation on an energy eigenstate. For every pair minimum and every one-charge state at momentum P, the residual has diagonal −iP. In fact the entire same-momentum block is −iP times the identity. Translated densities have identical matrix elements in that block, the centered positions sum to zero, and H preserves it. This holds separately for kinetic and interaction moments. For unit states the full residual norm lies between |P| and |P|+107²L²/2 since a<1. The upper bound is deliberately loose. No off-block norm equality is claimed. At P=2 failure is compulsory, already for free particles. At P=0 the projection gives no obstruction. A cut on a finite ring cannot decide bulk boost covariance.

**Certified independent dispersion diagnostic.** For any differentiable branch interpolation the integral from 0 to 2 of E E′−P is R(E)=[E(2)²−E(0)²−4]/2. The algebraic endpoint difference needs no interpolation. [Lean](Boost.lean) splits off the separated contribution R(T), leaving R(E)−R(T), the change of invariant mass squared due to binding divided by two. On all 64 original rows R(w)>0, R(T)<0 and R(E)−R(T)<0. Thus the free line already fails exactly, dressing reverses the sign for the separated edge, and binding contributes an additional defect in every case. These are spectral tests of a putative bulk boost, distinct from terms of a finite commutator. The [summary](summary.log) gives bounds in millionths. A disappearing finite-volume gap could hide the binding defect in a test of total mass alone.
