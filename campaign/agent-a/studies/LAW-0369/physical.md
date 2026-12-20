# Independent physical audit · What can closed sources actually measure?

I received the question of spectral uniqueness, conservation, causal support and the applicability of Weinberg–Witten. I used [LAW-0368's conventions](../LAW-0368/pole.md) and developed this attack before seeing the new scores. The examples are exploratory linear continuum controls. Units set c and a reference length to one.

## A degeneracy even with two finite calibration readings

For conserved external sources let $I=T^{\mu\nu}T'_{\mu\nu}$, $J=\mathrm{tr}(T)\mathrm{tr}(T')$ and $z=q^2-(\omega+i0)^2$. Exchange through independent free massless and massive spin-two fields gives

$$
\mathcal A=(I-J/2)/z + (I-J/3)\sum_i a_i/(z+s_i),\qquad a_i,s_i>0.
$$

Each massive rest-frame residue is the Euclidean norm squared of the traceless spatial stress on the diagonal, since conservation removes the time row. This supplies five positive polarizations per extra mass. See [Porrati on the flat-space trace change](https://arxiv.org/abs/hep-th/0011152). These are additional fields and universal couplings by assumption. No nonlinear completion or order origin follows.

At $x=q^2$, the static transverse traceless (TT), current and nonparallel null-beam factors relative to GR equal $1+f(x)$, $f=\sum_i a_i x/(x+s_i)$. The beam angular shape remains $(1-\cos\theta)^2$. Parallel beams remain silent. Dust instead gives $1+4f/3$. Thus an overall change of G calibrated on dust cannot remove the split. The weights and squared masses

* one pole $(a,s)=(1,1)$
* two poles $(1/3,1/3),(1,3)$

give the same massless residue and exactly the same $f(1)=1/2$, $f'(1)=1/4$ for **every** conserved source pair. The two-pole excess minus the one-pole excess equals $x(x-1)^2/[(3x+1)(x+3)(x+1)]$. At $x=4$ the TT factors are 9/5 and 171/91, the dust factors 31/15 and 593/273. Comparing at another momentum or measuring $f'(0)$ breaks the tie. Thus matching one finite value and slope and satisfying positivity cannot identify the high-momentum departure. Neither rival was fitted to actual order data.

For a stationary isolated nucleus, integrating $\partial_k(x^i T^{kj})$ over space gives $\int T^{ij}=0$ when the boundary term vanishes ([Laue theorem](https://arxiv.org/abs/1808.09320)). Binding energy enters the total mass. The dust factor is usable when the source is unresolved. At nuclear momenta stress and energy form factors are required. A larger density factor alone implies no anomalous composition dependence. A detector charged from an internal battery must include the battery's deficit and heat. Counting just the new record would overstate the monopole.

## A separated current test with no open beam ends

Use two coaxial assemblies, each containing thin stationary circulating light streams of radii 1 and 2 with signed energy currents $j=(1,-1/4)$. Each stream has energy per length $|j|$ and momentum along its tangent. The circulating flux is divergence free. In an ideal free ring the guide supplies tangential tension $|j|$ to cancel the stream's tangential stress and hence its radial divergence. A sufficiently massive guide permits this tension and contributes energy even under reversal. The pair has zero net angular momentum because $\sum j_i r_i^2=0$. Prepare both signs independently in each assembly with the same energy. Total stress is conserved in the stationary flat approximation. The mutual force is first order in G. Measure its change under reversal with symmetric supports or infer interaction work by integrating the force over gap. The double difference $[W_{++}-W_{+-}-W_{-+}+W_{--}]/4$ isolates the current exchange when no other preparation-dependent odd current is present. Return paths are included. Switching, friction, transient radiation, apparatus noise and attainable precision remain unmodelled.

For gap $h>0$ the static Yukawa integral after common azimuth integration is

$$
C_m=2\pi\sum_{i,j}j_i j_j r_i r_j \int_0^{2\pi}\cos u\,e^{-m d_{ij}}/d_{ij}\,du,
\quad d_{ij}^2=h^2+r_i^2+r_j^2-2r_i r_j\cos u.
$$

The work ratio to GR is $1+\sum a_i C_{\sqrt{s_i}}/C_0$. Local polynomial contact terms cannot connect the separated assemblies. [Independent code](physical.py) checks exact calibration and compares 256 and 512 midpoint panels, agreeing within $10^{-11}$ as a convergence check. For gap 0.5 the ratios are 1.810407 and 1.894704. For gap 2 they are 1.494849 and 1.430420. The ordering **reverses** despite pointwise positive Fourier difference because mutual work between separated sources is a cross term. This is a steady-state test, requiring a reference length, clock, prepared currents, weak-field regime and equilibration. No finite settling guarantee follows.

## Cone and particle interpretation

The retarded Klein–Gordon kernels here have the same Minkowski characteristic front by construction, with massive tails and group speeds $q/\sqrt{q^2+s_i}$. A static reading cannot select a retarded prescription. Even a scalar trace channel with denominator $q^2+s-(\omega+i0)^2/w$ has the same static response for every positive w and positive spectral weight, despite differing fronts. An order-derived exchange still needs real-time boundary conditions and a common matter comparison.

[Weinberg–Witten](https://doi.org/10.1016/0370-2693(80)90212-9) concerns a massless helicity-two state carrying momentum measured by a Lorentz-covariant conserved stress tensor with suitable physical matrix elements. The massive controls evade the massless premise. The GR sector uses gravitational gauge redundancy and lacks such a local gauge-invariant total tensor. Finite-order algebra alone supplies neither continuum one-particle states nor their normalized forward stress matrix element. It cannot establish that a putative continuum graviton escapes this theorem.
