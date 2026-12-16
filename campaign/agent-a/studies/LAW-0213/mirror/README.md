# Can all seven unwanted Spin(10) corners be gapped at once?

[Forecast](plan.md) · [Exact chain reduction](chain.py) · [Inertia](certificate.py) · [Results](certificate.log) · [Independent controls](tests.log) · [Patch extension](patch-plan.md) · [Lean](Patch.lean) · [Replay](replay.sh)

**Yes for a deliberately nonlocal rival.** With global Spin(10), the seven unwanted periodic corners have unique block grounds and first gaps above 1.984 hopping units. A momentum extension admits one low visible chiral 16. The interaction violates position-space locality, and local gauge invariance has not been implemented. The [earlier local model](../../LAW-0212/color/README.md) remains open at these corners. No lattice enters the causal order experiment.

## Changed interaction

Use periodic momentum in [−π,π)³ as a diagnostic of the internal Wilson regulator only. Take a visible c and mirror d spin doublet, each spin a chiral 16, with free matrix

    τ₃ σ·sin p + τ₁ W,   W=Σ(1−cos pⱼ).

At each of eight corners use the [old J vertex](../../LAW-0207/color/README.md) on d **in momentum space**. Drop the separate Casimir and flux. At a corner with j components π the complete block on 64 fermionic modes is

    H=w Σᵢ(cᵢ†dᵢ+dᵢ†cᵢ)+Δ J,      w=2j,    Δ=16,
    J=P_odd+2(P_even−|S⟩⟨S|),     S=(empty+full)/√2.

Global SU(32) acts simultaneously on c,d at this corner and preserves S by its determinant. This contains the desired Spin(10). The isolated d has a unique ground, gap Δ and single-orbital addition and removal weights 1/2 at Δ, matching the gap-restored calibration. At w=0 all 2³² visible states remain free. The ground degeneracy quoted below counts the full block before imposing fermion parity. A free origin spectator can restore a specified parity.

## Analytical reduction and exact integer certificates

Order modes in c,d pairs. Fix the r singly occupied pairs and b doubles. Each single pair behaves as a two-state spin. The kinetic term flips each with amplitude w. For k singles in d the diagonal energy is Δ on odd b+k, 2Δ on even b+k, except for Δ at b+k=0,32. The only residual interaction links d-empty and d-full with the same visible occupations, amplitude ±Δ.

The r spins decompose into total spins r/2−i. Their multiplicities are binom(r,i)−binom(r,i−1), by subtracting adjacent weight counts. Each chain runs k=i,…,r−i. The squared coupling at link l=k−i to l+1 is w²(r−2i−l)(l+1), from the spin raising coefficient. Only maximal spins reach the extreme d configurations.

- For each visible set A with 0<|A|=r<32, its d-empty endpoint connects to a block with A doubled and the complement singly occupied entirely by d. Join the maximal-spin chains of lengths r+1 and 33−r at these endpoints. There are binom(32,r) choices.
- The all-single maximal-spin chain links to the empty and fully occupied Fock vectors at its ends. This central chain has 35 states. All coupling signs can be absorbed in a basis choice on each open chain.
- The other chains stay disconnected, including all smaller-spin sectors. Their multiplicity includes binom(32,r) binom(32−r,b). The code verifies a total dimension 2⁶⁴.

For a rational test energy a/b (b>0), successive leading determinants obey D₀=1, D₁=bv₁−a and Dᵢ=(bvᵢ−a)Dᵢ₋₁−b²wᵢ₋₁²Dᵢ₋₂ for diagonal v and links wᵢ. Count sign changes omitting zeros. Gaussian elimination gives the inertia when all pivots are nonzero, and intermediate zeros have opposite neighboring signs so the count extends by continuity. Final determinant zeros at test points are rejected. [Certificate](certificate.py) bisects candidate roots 315 times, then counts **every block** at both endpoints of both intervals and bounds the gap interval width below 10⁻⁸⁵. The full reduction is analytical. Lean proves the square-completion step. [Independent numerical checks](tests.py) compare eight direct Fock matrices at four labels with the chain spectra.

| j | Multiplicity of corners | Δ=16 first gap, certified open interval | c addition weight at first gap | d addition weight |
|---|---:|---:|---:|---:|
| 1 | 3 | (1.9840635,1.9840636) | .499998 | .492062 |
| 2 | 3 | (3.9919597,3.9919598) | .499999 | .497991 |
| 3 | 1 | (5.9946308,5.9946309) | .500000 | .499105 |

The first excited space has dimension 64. The weights are numerical per label, rounded, using ground and excited eigenvectors. Adding label zero to a symmetric central state with m d occupations uses the square root of m/32 for c and minus the square root of 1−m/32 for d. Occupations on the joined full-side chain run in reverse. The script verifies both total weights and the full commutator identity e⟨c†⟩=w⟨d†⟩ at excitation e. An early orientation error failed this test and was corrected.

**Rivals and failures.** Deleting only the off-diagonal coherence in J leaves all three Δ=16 gaps above .01, though the isolated ground is then degenerate. Increasing Δ to 64 fails j=1 with a gap near 7.43×10⁻¹⁵. At 256 and 1024 every class fails. The [Gaussian rival](../../LAW-0209/color/README.md) couples d to an extra orbital with hopping 16. It matches the isolated response at Δ=16, but (16,0,−w) is a zero vector in c,d,extra order. Measuring c distinguishes it even when d alone is blind.

## Exploratory extension on the full zone

Within radius δ=1/64 of each corner (using shortest periodic displacement), choose the helicity eigenspaces of σ·sin p. For a generic pair p,−p put the 16 labels of each momentum at one common helicity into a single 32-label block. Repeat for the other helicity. Fix a phase convention for each spin basis. Each full d has total momentum zero modulo reciprocal vectors, so J preserves translations. At self-inverse momenta use the original two spins in one block. Set J to zero outside the eight patches.

For offset norm r≤δ, write k=‖sin p‖. Then r(1−r²/6)≤k≤r and |W−2j|≤r²/2. Compared to a corner the perturbation norm per block is ≤32(r+r²/2), since each occupied pair contributes at most the single-pair operator norm. The min-max principle bounds every unwanted patch gap below by 1.984−64(r+r²/2)>.976.

In the origin patch first retain ±k on c and ∓k on d, with W=0. The isolated d gap stays ≥16−64k, allowing for its shifted ground. The c branch fills the negative helicity and has first excitation k. Turning W back on shifts each ordered level by ≤16r². The first gap lies in k±32r², above .499r with slope one at the origin. The low band has exactly 2³² states per block connected to the free visible Fock states, costing at most 32k+32r² above ground. Higher states cost at least 16−64k−32r². This counts one low Weyl multiplet, without a claim of a zero mirror matrix element. Outside the patches the free gap is √(k²+W²). If any component has magnitude ≥δ the gap is ≥2 sin(δ/2)>.0156. Otherwise k²≥.999r² with r the norm from zero, r≥δ. [Patch.corner, origin, free and slope](Patch.lean) check the scalar bounds and continuum slope implication. Z3 checks six exclusions.

**Cost of the construction.** On the empty Fock vector, ‖[H,d_{p,a}]|empty⟩‖² equals Δ² in a patch and zero outside. Indeed annihilation after the full-state creation leaves a normalized hole. The free commutator kills the vacuum. This discontinuity cannot occur for a translation-invariant, uniformly finite-range even position-space Hamiltonian. Its local commutator with an annihilator is odd. Vacuum overlaps of two such operators at disjoint supports vanish, giving a trigonometric polynomial in momentum. Thus the price of this counterexample is explicit. Momentum-dependent spin frames, interactions that are discontinuous at patch boundaries and the absence of local color dynamics preclude a local covariant completion claim. The uniform one-block bound does not give a theorem about all multiparticle thresholds with fixed total momentum. Hamiltonian time and lattice pitch remain background inputs. A fundamental metric with identical records remains possible.
