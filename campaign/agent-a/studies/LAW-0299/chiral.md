# Two isolated chiral rings in the bare charge basis

[Forecast](chiral-plan.md) · [Exact inertia calculation](chiral.py) · [Replay](chiral.log)

**Finding.** The three-harmonic periodic mirror can acquire a unique neutral ground state and a gap of $0.07819258\pm0.00000002$ with quartic and sextic interactions. A change of length at fixed harmonic count brings back a doublet. This finite test uses the original charges and dispersing modes. It proves no size-independent mirror gap or local chiral lattice regulator.

## Geometry and interactions

Take the two boundaries of a strip as independent rings of circumference $\pi R$, with no tunneling, shared interaction or field in the interior. Isolation is imposed. Retain L harmonics per species on each ring, with momenta $k_j=(2j+1-L)/R$ for $0\le j<L$. Odd L is periodic and even L antiperiodic. This spectral cutoff keeps a linear kinetic term and avoids a second crossing within the retained momenta. It is nonlocal in a spatial site basis. The strip has no dispersing bulk. In particular this construction does not solve the problem of isolating edges in a local microscopic slab.

For species in the order $(3,4,5,0)$ the mirror velocities are $s=(1,1,-1,-1)$ and the target has velocities $-s$. The Hamiltonian on the mirror is

$$
H=\sum_{a,j}s_a k_j n_{aj}
+\frac{2u}{R}\sum_{p\in\mathbb Z}\sum_{a<b} W_{ab}\rho_a(p)\rho_b(-p)
+\frac{4g}{R^4}\sum_{\ell}(T_\ell+T_\ell^\dagger).
$$

Here $\rho_a(p)=\sum_j c^\dagger_{a,j+p}c_{a,j}-\delta_{p,0}L/2$ with out-of-range labels omitted. Use $W_{13}=1,W_{14}=W_{23}=W_{24}=-1$, all other entries zero, and $u=1/2$. These are interspecies density couplings including the half-filling counterterms. The primitive transfers are the [LAW-0297 null vectors](../LAW-0297/mirror.md) $\ell=(1,-2,1,2),(2,1,-2,1)$, evaluated directly on the bare Fock space.

For each transfer choose $|\ell_a|$ different harmonics within each species. Write the fields in ascending species and harmonic order, creating for a positive entry and annihilating for a negative one. Keep only words with zero net momentum, without wrapping. Multiply each word by the product of $j'-j$ for the two repeated species with $j<j'$. Their sum is $T_\ell$. The factors arise from differentiating a field in each repeated pair and antisymmetrizing. A contact product of identical undifferentiated fields would vanish. The two momentum differences give $4/R^2$ and six fields after spatial integration give another $1/R^2$ up to absorbed constants. This fixes the sign and units of g in the table. No flow of the bare coupling has been assumed.

The gauge anomaly vanishes since $3^2+4^2=5^2+0^2$ and the two chiralities balance. Both words conserve $Q=(3,4,5,0)$ and an additional $P=(4,-3,0,-5)$, as well as parity. Both are null and mutually orthogonal for the signed form with diagonal s. Their signed occupation changes are distinct, so each word and its adjoint are included once. The density interaction supplies an allowed quartic. There is no primitive four-field null transfer for the two displayed vectors' neutral sublattice. Indeed the two independent charge constraints give $\delta n_3=-(3x+4y)/5$, $\delta n_4=(4x-3y)/5$ for $x=\delta n_1,y=\delta n_2$. If the total absolute change is at most four, parity even and the transfer nonzero, neither pair can have norm one (an integer rotated unit vector is impossible). Both pairs must then have absolute-entry sum two. The options $(\pm2,0),(0,\pm2),(\pm1,\pm1)$ fail integrality. U(1) alone need not impose the extra charge P.

## Exact small-ring test

The numerical scan informed the coupling choices below. In particular $g=12$ was chosen after seeing the three-mode transition. All positive entries enclose the energy to within $2\times10^{-8}$ in the prescribed units. A zero in the unique-ground gap column denotes exact degeneracy.

| L | R | g | Ground multiplicity | Unique-ground gap | Gap above ground space |
|---:|---:|---:|---:|---:|---:|
| 2 | 2 | 0 | 1 | .68946869 | .68946869 |
| 2 | 2 | 1 | 1 | .67188176 | .67188176 |
| 2 | 2 | 12 | 2 | 0 | 1.67507652 |
| 3 | 3 | 0 | 8 | 0 | .37877067 |
| 3 | 3 | 1 | 2 | 0 | .01249739 |
| 3 | 3 | 12 | 1 | .07819258 | .07819258 |
| 4 | 4 | 1 | 1 | .35591767 | .35591767 |
| 4 | 4 | 12 | 1 | .48833746 | .48833746 |
| 3 | 4 | 12 | 2 | 0 | .24765923 |
| 3 | 5 | 12 | 2 | 0 | .07158357 |
| 3 | 6 | 12 | 2 | 0 | .01544277 |

For $u=g=0$, the periodic ring has four free complex zero modes, or 16 ground rays, and the antiperiodic gap is $1/R$. In the table g = 0 keeps the quartic. Unique ground states are neutral under both background-subtracted charges with even parity and zero momentum. At $L=R=3$ a doublet with $(Q,P)=\pm(1,-2)$ gives way to that unique ray. At $L=R=2$ the large-g doublet instead carries $\pm(2,-4)$. None of these count statements assumes a fixed charge sector.

The script enumerates all $2^{4L}$ occupation states. It splits them by two centered charges, twice the harmonic momentum in integer units, and parity. At L = 4 the 65,536 states occupy 3,273 blocks of dimension at most 212. Multiplication by $4R^4$ makes every block integral. Floating-point spectra only propose cuts and rotations. At each rational cut an integer-rounded eigenvector matrix gives a congruence of the shifted block. Strict absolute diagonal dominance is verified by integer arithmetic, proving that the congruence matrix is invertible. Scaling the off-diagonal entries continuously to zero then preserves inertia, so counting negative diagonal entries counts the eigenvalues below the cut. Gershgorin bounds discard blocks wholly above the cuts. In degenerate cases each contributing block supplies one low root, and the exact characteristic-polynomial gcd changes sign within the ground bracket. This proves they share that root. The upper bracket certifies the next level without asserting an exact degeneracy there.

## What survives

The target has creation charges 3 and 4 on its negative-slope branches and 5 and 0 on its positive-slope branches by the exact number commutator. Its free energies persist at every g by the decoupling assumption. The periodic total system therefore retains the target zero-mode degeneracy even when the mirror becomes unique. The mirror test separates isolation from the finite-chain hybridization of LAW-0298. It still changes spin structure when L changes parity, and changing R at fixed L reduces the ultraviolet cutoff. A convincing bulk result would require growing L and R together at fixed spin structure, controlling the regulator, locality and gauge response. Ring length, kinetic normalization and the quantum time evolution law are supplied. A fundamental metric remains compatible.
