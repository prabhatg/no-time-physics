# Energy, charge and the fourth constraint

## A limitation on full-energy models

The spatial trace equation of the linear candidate sees the imposed matter density. Every compact double curl, or compact change of the force-balanced segment stress, has zero integral and first moment on a local lift. A mass hop m from x to y without other changes requires m(y−x)=0. A checkerboard change (+1,−1,−1,+1) on one square does preserve the dipole. Its centered Fourier symbol is −dₓdᵧ, produced by hₓᵧ=hᵧₓ=−1/(2Z) on the face. This motivates the [quadrupole model](matter.md). Recoil, a background or a noncompact field dressing can change the mobility conclusion.

**Stronger conditional theorem, analytical.** Suppose a closed one-body sector on the infinite translation-invariant cover has a differentiable finite N-orbital Bloch Hamiltonian H(k) and a local energy insertion G(k,q) with G(k,0)=H(k). Suppose the exact energy density is the local trace record, so every allowed compact change has zero monopole and dipole, giving

$$H(k+q)G(k,q)-G(k,q)H(k)=O(q^2).$$

Differentiate in qᵢ at zero. Then $(\partial_i H)H+[H,\partial_{q_i}G]=0$. Multiply by $H^{2r-2}$ and take the trace. Cyclicity kills the commutator, so all $\partial_i\operatorname{tr}(H^{2r})$ vanish. For r=1,…,N, Newton identities fix the spectrum of H². Continuity on the connected zone fixes the spectrum of H including degeneracies and zero. **Every band is flat.** For finite hopping range R₀ and s distinct energies the time-evolution operator is a polynomial in H of degree at most s−1 by spectral interpolation. Transport from a localized state has bounded support within (s−1)R₀ for all times.

An equivalent check uses the midpoint energy dipole D=(XH+HX)/2. Then [H,D]=[H²,X]/2. A local change of density adds a translation-invariant matrix whose commutator has zero diagonal in the band basis. [Lean](Bridge.lean) verifies the midpoint and nonzero-band velocity implications, and the [five-site witness](spectra.log) gives a nonzero entry at separation two. The power-sum argument is analytical. A discontinuous removal of just q=0 on a finite torus does not establish the hypotheses. Ordinary linearized gravity does not identify this trace with its own full nonlinear gravitational energy. In the literal old basis m is diagonal, so a Hamiltonian equal to the sum of its trace readings could not contain off-diagonal hopping in the first place.

## Does projecting preserve transport?

A pointwise trace projector on the old **segment** stress commutes with the old force constraint. It does not commute with the old square hopping. The square changes the trace on resolved segments even though the integrated change is zero. A projector onto the same fixed trace on both sides of a single move kills that move. In the strictly projected original move alphabet every pair hop disappears and there is no electric winding. This is different from imposing only an integrated trace, allowing virtual violations, or compensating with a changing matter density. In the new source theory the fourth constraint is first class in the free case and sourced in the presence of matter. The old quartet has not been transported through the new theory with all interactions intact.

## Low temperature on a restricted ring

Keep the original compact rules without the fourth projection. Confine pair motion to x on two adjacent rails with fixed +y separation. Each flavor has one spin label. At every rung ab move together (pair A), and cd move together (pair C). Equal occupations within each pair define an invariant subspace. Global particle numbers now scale with L. At m=0 the old center Gauss law forces A and C to coincide. Each occupied rung is a hard-core quartet containing one electric charge. Fermionic seam signs cancel within a pair. The other directions of matter hopping are disabled. All even vacuum shifts remain.

In the strong electric limit h/J→0 at fixed volume, a pair moving to an empty neighbor costs 3J on six changed bonds. Two signs and two choices of moving pair give the same −4h²/(3J) for a return as for translation of the quartet. The [integer matrix calculation](rail.log) includes both. There is no second-order repair from another face because each face has a private diagonal. Pure vacuum terms give a configuration-independent shift. With j=4h²/(3J) and N quartets, the leading effective Hamiltonian is

$$-j\sum_i(e^{i\theta_i} b^\dagger_{i+1}b_i+\mathrm{h.c.})
 +2j\sum_i n_i n_{i+1}-2jN.$$

At N=1 the twist energy E₀(π)−E₀(0) is 2j(1−cos(π/L)) and D=L E₀″(0)=2j/L. At half filling on an even ring, staggering the transverse spin maps this model to the antiferromagnetic spin-½ Heisenberg chain with exchange 2j. The [known zero-temperature stiffness, Eq. 22 and thermodynamic discussion](https://arxiv.org/pdf/cond-mat/0105462) implies D→j/2 with logarithmic corrections **for this effective chain**. A finite stiffness means a response to twist. The current at zero phase vanishes, and at fixed small total twist its scale falls as 1/L. The original high-temperature factorial bound used only four particles.

| L, half filled | D/j | Ground twist energy / j | Thermal cost / j, βj=8 | βj=32 |
|---|---:|---:|---:|---:|
| 6 | 0.613250 | 0.482554 | 0.395912 | 0.460893 |
| 8 | 0.592385 | 0.353844 | 0.267229 | 0.332183 |
| 10 | 0.581264 | 0.279547 | 0.193048 | 0.257886 |
| 12 | 0.574289 | 0.231072 | 0.144855 | 0.209411 |

[Full numerical ED](rail.py) uses fixed-N canonical traces, energy cost β⁻¹ log[Z(0)/Z(π)], and a differentiated ground eigenvalue. Eigenvector residuals are below 10⁻¹⁰ in hopping units, single-particle and direct-exchange stiffness checks below 10⁻¹⁰. These are numerical checks, not interval bounds. At βj=2 the half-filled cost falls from 0.168246 to 0.013432 over even L=6…12. No extrapolation of the finite-temperature or unrestricted three-dimensional phase follows.

## An exact symmetry behind the ring result

The physical reviewer found a stronger protection than second-order perturbation. Let μᵢ be parity on one private diagonal of face i. The hop dressing Xᵢ=S(wᵢ)+S(−wᵢ) anticommutes with μᵢ even with cutoff and commutes with the others. Put pᵢ=(−1) to the total pair occupation on rung i. The conserved labels pᵢμᵢ₋₁μᵢ are +1 in the component generated from zero-tension quartets. For an even periodic ring at zero twist define

$$\eta^+=\sum_i(-1)^i\mu_{i-1}E_i,\qquad E_i=A_i^\dagger C_i^\dagger,\qquad
\eta^z=\tfrac12\sum_i(n_{Ai}+n_{Ci}-1).$$

On two rungs with Tᵢ the sum of both undressed pair hoppings, [Tᵢ,Eᵢ]={Tᵢ,Eᵢ₊₁}pᵢ. This is an exact 16-state integer matrix equality. Commuting through Xᵢ leaves a factor μᵢ₋₁pᵢ−μᵢ, zero in the stated sector. The electric energy and even shifts commute with η. The local raising and lowering commutator is n_A+n_C−1. Together they give an SU(2) algebra on the direct sum over pair numbers. This is a charge-changing spectrum symmetry, not an electroweak force. It does not establish a gapless thermodynamic phase. The argument excludes additional flavor-changing interactions, chemical potentials and general twists.

**Matched rival.** Keep one equal-rest-mass label per site, charged or neutral, and one fixed neutral center-odd spectator. Swap charged and neutral labels directly with strength j. Every site has even center parity and unchanged mass. This passes the N=1 twist calibration with a constant energy offset. At L=12, half filling, D/j=0.643951 versus 0.574289 in the quartet model. The direct channel is allowed by a rest-mass constraint. Its exchange energy is missing from that record, so it fails the full-energy test. No elementary spinor has been liberated. For related center-of-mass constraints see [Pretko, 1702.07613](https://arxiv.org/abs/1702.07613).
