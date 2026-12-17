# Six coupled fields with equal initial energy and opposite transfer histories

**The extra modes can become dominant within a few dozen cycles.** A launch chosen from the growing linear solutions places 50.32% of the nonlinear system’s energy in the specified extra bins at twelve periods. The twin with reversed velocities places .00172% there. Both have identical initial fields, energies, Fourier powers of coordinates and velocities separately, total charges and spatial momentum. The phase between field and velocity distinguishes them. The controls are deliberately prepared classical waves, with no inferred probability for a primordial state.

[Initial forecast](design.md) · [Checks added after scoring](extension.md) · [Evolution](full.py) · [Algebra](ward.py) · [Scores](score.py) · [Log](score.log) · [Period records](epochs.dat) · [Conversion stress](entropy.log)

## Dynamical system

Take the global canonical scalar sector and [two signs of the flat orbit from LAW-0273](../../LAW-0273/geometry/README.md). Work in a periodic plane-symmetric patch of length 32/m, without expanding the box. Set 2S/f=u+b+i(a+p), 2T/f=u−b+i(p−a), √2 X/f=x+iy and m²=32G⁴/f². In dimensionless coordinates mt and m times spatial position the six real fields q satisfy

    J=(u+ip)²−(b+ia)²,     D=u²+a²+b²+p²
    V₀=|1−J²|²/32,         Vₓ=(x²+y²)|J|²D/2
    q″=∂²_space q − ∇_q (V₀+Vₓ).

All energy densities in this equation use m²f² as unit. The stored total uses G⁴. [SymPy](ward.py) verifies the sum of auxiliary-field squares in these coordinates, all six force components and both infinitesimal phase torques. No hidden-sector contacts, fermions, gauge fields or trace source enter this isolated control. The sharp wavevectors follow from imposed planar symmetry and periodic length. This is an invariant sector of the classical PDE before truncation, without generic transverse scattering.

Use Fourier Galerkin modes −K through K with K=32 centrally. Compute all potential forces at 9K uniformly spaced points before projection. A degree-seven force has modes through 7K. Wrapping by 9K cannot fold any omitted harmonic into the retained band. A degree-eight energy likewise integrates exactly in space for these trigonometric polynomials. The linear wave substep advances each harmonic by its exact free rotation including the free zero-mode drift. The nonlinear substep is a momentum kick. Compose symmetric drift–kick–drift steps at fractions r, 1−2r, r with r=1/(2−2^(1/3)) to cancel the third-order local splitting error. This removes nearest-neighbor dispersion from the free propagation. It does not remove a finite mode cutoff, nonlinear splitting error or the restrictions of one spatial dimension.

## Initial energy, phase and withheld targets

Let T=7.8632903/m be the computed period of the unperturbed half-energy orbit at its upper turn u⁴=1+√.5. We count T as a reference after the nonlinear orbit changes. Add cosine perturbations as specified in the [design](design.md). Evolve independent linear fundamental solutions on the homogeneous background for b at mode 2 and x at mode 0. The real time-reflection symmetric monodromy matrix has equal diagonals. With off-diagonals c,d the eigenvector has velocity/displacement ±√(d/c) in units of m. Choose the expanding sign for each mode, giving .36972044 and 3.1914523. The reverse preparation chooses both contracting signs. This is costed phase information. The velocity reversal changes both quadratures without changing the initial powers, and produces the backward extension of the same reversible solution. A theory reading only populations cannot select that orientation.

For a group of real fields A define H(A) as its spatial mean kinetic plus gradient energy. Divide by total E to form four nonnegative bins H(u,a), H(b,p), H(x,y)+⟨Vₓ⟩ and ⟨V₀⟩. Call the middle two normal and X. The decomposition respects the relative phase rotation. The shared potential is left in its own bin. Assigning the full X interaction to X is a convention. These energies are not asymptotic particle counts.

| t/T | Growing normal | Growing X | Reverse normal | Reverse X |
|---:|---:|---:|---:|---:|
| 0 | 1.88×10⁻⁷ | 9.93×10⁻⁵ | 1.88×10⁻⁷ | 9.93×10⁻⁵ |
| 8 | .001714 | .03194 | 1.21×10⁻⁸ | 1.61×10⁻⁶ |
| 12 | .14480 | .35838 | 4.69×10⁻⁹ | .00001724 |
| 24 | .19257 | .56896 | .00002462 | .002559 |

Both eight-period ratios exceed the forecast 100, reaching 141,642 and 19,779 in the refined run. The twelve-period sum exceeds the predeclared .01 threshold. A timing error of ±T/4 near 12T spans .338–.503 for the growing sum. At 24T the final record lacks a future half-window. The conclusion depends strongly on launch amplitude. Reducing every perturbation and velocity by 10⁴ yields a sum below 10⁻⁸ at twelve periods, and still below .002 at twenty-four. The observed large transfer is therefore neither a universal lower bound nor a prediction for quantum initial fluctuations.

Additional mixed-sign launches with unchanged initial powers give .19679 (only b expanding) and .42279 (only X expanding) at 12T. A uniform prior over the four sign assignments gives a frequency 1/4 above .5 on these four deterministic cases at that time. This exploratory threshold changes classification under small timing changes. Omitting b,p,x,y from the original preparation keeps those fields identically zero.

## Numerical checks and energy budget

The signed work rates in units of E per unit mt follow from the periodic equations. They are −⟨∂_(b,p)V · (b′,p′)⟩/E and +⟨∂_(u,a,b,p)Vₓ · (u′,a′,b′,p′)⟩/E. The second expression follows after canceling the explicit x,y work. With 64 readouts per period the integrated signed works to 12T agree with the bin changes to 10⁻⁵ of initial energy. The original 16-sample cadence misses the growing X transfer by .00790. The stored pressure is the directional mean for a plane-symmetric field in three dimensions, equal to kinetic energy minus one third of gradient energy minus both potentials. At 12T the previous-period mean pressure divided by energy is −.0533 growing and −.1148 reversed. The state is not radiation.

The [score log](score.log) uses 64 readouts per period. Relative energy drift stays below 9.76×10⁻⁶ at 128 steps per period and below 6.08×10⁻⁷ at 256. Changing time step alters either energy fraction by less than .000097 across the two scored histories. K=16 and 48 controls at the coarser step change the K=32 histories by less than 2×10⁻⁹ in absolute fraction. Tiny reverse-mode values can have substantially larger relative error. Both phase charges and the integrated momentum remain below 10⁻¹² in the solver units. A stationary vacuum stays at zero energy. Energies are numerical, with no proof of long-time continuum convergence.

[Period records](epochs.dat) list the case index in score-log order starting at zero. The two central histories at 256 steps use indices 1 and 5. Cases 8–12 are the slice, only b growing, only X growing, tiny and rest controls. The last two columns are the real second cosine amplitude of b and mean x. Log entries below 10⁻¹² in magnitude print as zero. The replay preserves full precision internally.

## If the energy were converted suddenly

The [Arb stress](entropy.py) first converts fraction F to massless decoupled radiation and the entire balance to a visible equilibrated bath with equal energy and entropy degree counts g. If visible entropy is then conserved until ideal neutrino decoupling at g=10.75, one neutrino flavor carries 7/4 degrees. The hypothetical contributions are

    ΔN_eff=(43/7)(10.75/g)^(1/3) F/(1−F),
    S_visible/S_all-visible=(1−F)^(3/4).

For g=106.75 (405) and F equal to both extra bins combined at 12T, the growing launch gives 2.89444 (1.85582) and visible entropy ratio .59177. The reverse gives .0000493 (.0000316). Using only the normal bin gives .48388 (.31025) in the growing case. A trial allowance .2 requires F≤.06540 (.09841). Arb encloses the arithmetic including rounding of the recorded fractions, without enclosing the field integration. Massive X energy would have to decay into relativistic daughters. The equations contain no visible bath, decoupling surface or conversion mechanism. Keeping coherent modes can invalidate this illustration entirely.

The time and length standards are separate inputs. Velocities, cycle counts and signs permit relative phase predictions. The duration scale m⁻¹ and the physical spatial period remain supplied. A metric model reproducing identical records survives.

Run **bash replay.sh** here or by path with the parent dependencies. This regenerates all scored cases, algebra checks, logs, periodic records and entropy stress.
