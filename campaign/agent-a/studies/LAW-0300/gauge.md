# A local gauge constraint changes what the detector sees

[Forecast](gauge-plan.md) · [checks](gauge.py) · [results](gauge.log)

**Analytical result.** A Wilson-line spin flip carries nearly unit low-energy strength under an exact local fermion-parity Gauss law in an invariant flat sector. On the size-32 torus the lower bound is 0.99847. A control with the same energies but a mismatched string gives at most 0.000031 in that window. A separate electric perturbation that mixes flux sectors changes a frequency sum rule by a term growing with the string length. The gauge group here is only the two-element parity subgroup. There is no chiral gauge completion in this result.

## Model and physical space

Use the [LAW-0299 target bound](../LAW-0299/pole.md) with a spatial periodic cubic lattice of even L ≥ 4, volume $V=L^3$, internal depth N and hopping unit one. All layer and spin components at spatial site x transform with a common sign. Put one qubit with Pauli matrices $Z_\ell,X_\ell$ on each undirected spatial edge. Multiply every spatial hopping by its $Z_\ell$, including the Wilson part. Retain arbitrary parity-even B interactions, gauging separated fields with fixed Z paths so the terms commute with
$$
G_x=(-1)^{n_x}\prod_{\ell\ni x}X_\ell .
$$
Restrict to $G_x=1$ at every site. Denote this gauged matter Hamiltonian by $H_m(Z)$. Let $F_p=\prod_{\ell\in p}Z_\ell$ and use
$$
H_0=H_m(Z)+\Delta\sum_p(1-F_p)/2 .
$$
The ground-state results below are conditional on preparing the lowest state within a chosen flat holonomy sector. A nonzero curvature gap in that sector does not select the holonomy. For an explicit extension allowing flux motion add
$$
H_{\rm move}=\gamma\sum_\ell P_\ell(1-X_\ell)P_\ell,\qquad \gamma\ge0,
$$
where $P_\ell$ projects onto configurations with both signs among the four plaquettes containing that edge. This positive, local, gauge-invariant term can change the plaquette values but annihilates all flat configurations. It makes the zero-flux subspace exactly invariant by design.

At fixed flat holonomy $\eta\in\{0,1\}^3$ choose a reference link configuration $z^\eta$ with seam signs $(-1)^{\eta_i}$. Every other representative is a vertex sign transform, since the ratio has trivial product around every loop. A physical state is fixed by its matter wavefunction on this reference configuration. Its amplitudes on other configurations are obtained by the corresponding site parities, with the overall normalization $2^{-(V-1)/2}$ for a normalized input. The constant vertex transformation fixes the links and enforces **even total matter parity**. This identifies the physical sector isometrically with the even Fock space at the twisted boundary. In particular a charged Fourier creator is not itself a physical test.

## The measured line and the cost of twisting

Take $k_i=(2\pi n_i+\pi\eta_i)/L$, $E=|\sin k|$, $t=\sum_i(1-\cos k_i)$, $S=\sum_{j=0}^{N-1}t^{2j}$, $w_j=t^{j-1}/\sqrt S$ and $c=t^N/\sqrt S$. Define $A_{x,\pm,f}$ by contracting the A fields with w and a fixed spin eigenbasis of $\sigma\cdot\sin k$, for flavor f. For a shortest ordered path $p_{xy}$ from x to y (move along x, then y, then z, breaking ties consistently), measure
$$
O_Z=\frac{1}{V\sqrt{16}}\sum_{x,y,f}
 e^{ik\cdot(x-y)} A_{x,+,f}^\dagger
 \prod_{\ell\in p_{xy}}(z_\ell^\eta Z_\ell)\,A_{y,-,f}.
$$
Each endpoint sign cancels the change in the string. This extended operator commutes with the local generators and does not change the flat sector. In the reference gauge it reduces to the momentum-selective neutral operator O of the parent. It requires a spin reference and a specified spatial path and holonomy.

At trivial holonomy the A mode on layer one at zero momentum commutes with the Hamiltonian. A Majorana made from this mode maps even to odd at no energy cost. Thus an even ground state is also an unrestricted ground state. For a twist let $\delta=\sqrt{E_0^2+c_0^2}$ calculated at a lowest allowed momentum $k_0$, using the same formulas. The Majorana $M=a(k_0)+a(k_0)^\dagger$ with normalized layer profile is a parity-changing unitary and satisfies $\|[H_m,M]\|=\delta$ by the canonical anticommutators. Applying M to either parity ground state gives a trial in the other sector, so the two minima differ by at most δ.

For $E>\delta$, the wrong occupations on the even ground state are each bounded by $c^2/(E-\delta)^2$. Indeed positive-helicity annihilation tries to lower energy by E up to a vector of norm at most c, whereas every odd final energy is at least the even minimum minus δ. Negative-helicity creation obeys the same bound. The neutral commutator $[H_0+H_{\rm move},O_Z]-2EO_Z$ restricted to the prepared sector has norm at most $\sqrt{17}c$ by the 32 directed pair hops in the [parent proof](../LAW-0299/pole.md). The expected commutator $\langle[O_Z^\dagger,O_Z]\rangle$ equals the mean difference of the two helicity occupations. Therefore the **unnormalized absorption strength** inside $|\omega-2E|<2uE$ is at least
$$
1-2\left(\frac{c}{E-\delta}\right)^2-17\left(\frac{c}{2uE}\right)^2.
$$
This avoids assuming that a charged spectral law in a restricted trace is identical to the unrestricted law.

| L = 32, N = 2, u = 0.1 | Axial momentum | Center in hopping units | Certified lower bound |
|---|---|---:|---:|
| Trivial holonomy | $2\pi/L$ | 0.39018064 | 0.9984712 |
| Negative axial holonomy | $3\pi/L$ | 0.58056935 | 0.9825074 |

At the very first twisted momentum $\pi/L$ this bound is vacuous. Gauss projection cannot simply be discarded. The twisted comparison concerns allowed modes, not a free-energy measurement.

## Control with identical energies

Conjugate the entire Hamiltonian by the local electric rotation $U=\prod_\ell\exp(i\theta X_\ell)$. This commutes with Gauss projection. With the state and detector conjugated too, the entire experiment is unchanged. Instead hold the accessible detector fixed at $O_Z$. In the original frame each Z on the string becomes a combination of Z and Y, with Z coefficient $\cos(2\theta)$. A Y flips the link sign. For these paths every edge has at least one plaquette containing no other path edge. For example choose a transverse direction, then at most one of its two plaquettes can share a bend with the ordered path. There is only one straight segment in each direction and no wrapping by a full period. Thus every nonempty subset of flips produces nonzero curvature. Projecting both sides to flat links multiplies each path coefficient by $\cos(2\theta)^{|p_{xy}|}$. The integer script checks this witness property for all 4096 and 46656 paths at L = 4 and 6.

At $\theta=\pi/4$ only x = y survives. For a strict spectral countertest take the trivial flat free matter sea at g = 0 with zero modes empty. Filled negative levels have even total occupation by flavor replication. The projected bare detector is the uniform sum of all momentum spin flips with fixed w, divided by $V\sqrt{16}$. Its expectation vanishes. The A block of the occupied one-body projector at nonzero momentum p is half the identity minus a layer matrix even in p times $\sigma\cdot\sin p$, so p and −p cancel the off-diagonal spin averages. The zero-mode prescription is spin symmetric. The Slater variance is bounded by the squared Hilbert–Schmidt norm of this one-body source, $16V/(16V^2)=1/V$. For the finite box choose $\Delta>2\max_z\|H_m(z)\|+2E(1+u)$, enough to put all curved final states above the window since the flux-motion term is positive. The remaining flat response stays at the prepared holonomy. Therefore the **same spectrum** gives bare strength at most $1/32768$ versus matched strength at least 0.9984712. This example uses a volume-dependent sufficient penalty and a deliberately changed detector relation. It is not a statement about loss of a particle under a basis change.

## Independent electric perturbation

Now omit $H_{\rm move}$ and add $-h\sum_\ell X_\ell$ directly to $H_0$. This mixes flat and nonflat links. A different exact result holds in the **infinite-temperature trace over the entire Gauss space**. Write $\|B\|_2^2$ for the normalized physical trace of $B^\dagger B$. For any real center ν,
$$
\frac{\|[H_0-h\sum X,O_Z]-\nu O_Z\|_2^2-
\|[H_0,O_Z]-\nu O_Z\|_2^2}{\|O_Z\|_2^2}=3h^2L .
$$
The left side compares normalized second spectral moments. In the Gauss projector expansion a product of generators flips the edges across a vertex cut. No nonempty cut has only one or two edges on this torus. Thus diagonal link operators and single flips on distinct edges are mutually orthogonal in this trace. Equivalently one can use the distinct nonzero plaquette flip patterns. For diagonal terms only the identity and the all-site generator remain, implementing even parity. Local contractions on up to four matter modes agree with the unrestricted infinite-temperature values because the unused modes have both parities equally represented. Different spin-flip monomials with distinct endpoints or flavors are orthogonal, all with squared norm 1/4. Commuting a given edge flip through its string supplies a factor of two precisely when it lies on the path. The result is $4h^2$ times mean path length, or $4h^2(3L/4)$. At L = 32 and h = .01 this is .0096 in squared hopping units.

This obstructs a volume-uniform transfer of the **same narrow moment estimate** at fixed electric strength. A variance increase can reside in weak high-frequency tails. It does not by itself disprove a low-energy line at zero temperature. The Hamiltonian supplies time evolution and the hopping frequency conversion uses ℏ. Distances use the specified grid, path rule and twist. A fundamental metric remains compatible with these measurement statistics.
