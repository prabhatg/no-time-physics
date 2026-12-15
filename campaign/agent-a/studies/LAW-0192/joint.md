# Ten gates on one set of events

Use four fixed-size histories with 128, 256, 512 and 1024 events, replicate zero, in the same order throughout. [Exact shared controls](state/ledger.py) · [Output](state/ledger.log) · [Power and calibration](audit.md). A **certified** result is a finite exact computation or SMT result under the stated algebra. **Proved** refers to the indicated Lean result. **Numerical** is diagnostic. An open inference has no proof. No measurement below is laboratory data.

| Sector and gate | Decision and proof status | Duration input | Length input | Fundamental metric still allowed |
|---|---|---|---|---|
| Gravity. Unique response to a point lapse and Newton coupling | **Certified fail** for uniqueness under a uniform calibration. Two responses to the same SJ moment differ on 4/4. **Proved** finite regional stress identity. G open. | lapse supplied | graph adjacency, no physical scale | yes |
| Vacuum and cosmology. Shift and integration datum | **Certified** constant on each connected component under the zero-gradient equation. 12, 7, 8, 14 components. **Certified** fluctuation cusp on 1024. Absolute energy and cosmological response open. | order for state, supplied generator for energy | embedding for field plane and volume | yes |
| Clocks. Agreement on two branches | **Certified** equal two-cover counts on all first diamonds. Dilation leaves records unchanged. No independent oscillator prediction. | order count | no length used | yes |
| Distance. Determine spatial separation of the two arms | **Certified fail** for absolute scale under the dilation rival. Spacelike arms and common endpoints survive. | count | relative order, supplied density to calibrate | yes |
| Quantum fields. Causal neutral susceptibility and moving pole | **Certified** 932 nonzero loop transfers, none on 128. No pole inference. Separate [recoil](current/README.md) and [positive-transfer](edge/README.md) gates fail the specified targets. | order, external rail and transfer generators | order for covers, rail and disk pitch supplied | yes |
| Gauge and charge. One conserved current and photon | **Proved** symmetric response obstruction. **Certified** all 11,829 interior hops forced zero for the specified minimal law. **Numerical** regulated phase fails Maxwell sign. No common current or dynamical photon. | destination order | field plane and strength supplied | yes |
| Particles and masses. Chiral flux and three Spin(10) families | **Certified** positive flux at five boosts on all four. Loss and direct scalar lift failures. Anomalies permit three families and rivals. Generation, mass spectrum, doubler removal and non-Abelian transport open. | antichains, supplied normal | affine embedding and density supplied | yes |
| Quantum measurement. Normalize two output records and identify the state | **Certified** two-arm probabilities normalize with visibility 0, 3/5 or 1. Unknown loss and channel mixing defeat identification. Born rule supplied. | causal circuit records | arms by order, phase and detector supplied | yes |
| Statistical mechanics. Does response fix fluctuations? | **Certified fail** for ratio alone. Scaling the symmetric part preserves the ratio and changes noise. Thermal equilibrium and dissociation open. | ordering, no physical temperature clock | no physical ruler derived | yes |
| Strong and nuclear. Transport an invariant and bind color | **Certified** a supplied diagonal SU(3) link changes loop trace 3 to 11/5 and preserves the color volume. No dynamics selecting it, confinement or nuclear binding. | cover paths | path count, external link | yes |

## Reproducing the gates

Let W and V be the two charged parts. The spectral moment Tr(W+V)² means the trace of the square, equal to Tr K². Scale each Gᵢⱼ by exp(−ε(fᵢ+fⱼ)/2). Its second moment derivative of order two in ε is 2Σcovers(fᵢ+fⱼ)². Change the coupling from f to f+Δf, with Δ the unweighted graph Laplacian. A constant gives identical readings, a unit pulse at the bottom of the first diamond gives 56 vs 44,338 on 128 and 246 vs 3,730,472 on 1024. This is a variance moment ambiguity, with no identification as stress. The [stress control](current/README.md) gives the independent Hamiltonian version. Requiring Λⱼ−Λᵢ=0 on covers leaves one datum per component, with a single value only if one ties components or retains the connected bulk. The equation itself is imposed. The state does not fix a vacuum subtraction.

At fixed records a dilation X→2X preserves all strict timelike comparisons exactly and changes all nonzero continuum separations. A recalibrated field strength f/4 preserves the phases too. The count experiment spends two paths per interval, with no instrument measuring the embedding. Set arm phase z=(3+4i)/5 on one cover, use unity elsewhere and read (1±visibility Re z)/2. A silent receiver must be reported separately from these conditional probabilities. For color put diag(z,z*,1) there instead. The determinant-one identity leaves the alternating three-index singlet invariant. These are controls that can be attached to every first diamond. The unperturbed sampling rule does not generate either apparatus.

One family uses six left-handed multiplets Q,uᶜ,dᶜ,L,eᶜ,νᶜ with multiplicities 6,3,3,2,1,1 and charges 6Y=(1,−4,2,−3,6,0). [SMT](guards.py) and the separate integer checks impose mixed color, weak, gravitational and cubic equations. There are two color fundamentals against two antifundamentals and four weak doublets. The alternative (1,−2,0,−3,2,4) also passes the subgroup equations. Identical copies at the events add no generation constraint. The 16 is a representation target. These sums do not construct a chiral regulator, establish full gauge anomaly freedom for a new dynamics or eliminate mirror states.

## Other branches and next falsifiers

| Application | Evidence and supplied law | Discriminating measurement |
|---|---|---|
| Mechanics, waves, special relativity | Massive cavity dispersion supplied, moving gap fails | Boost a pair at fixed rest spectrum and test the gap and recoil together |
| Optics, atoms and molecules | Two internal levels and a rotating-wave transition supplied | Counter-rotating shift and two independent transition frequencies |
| Weak physics and flavor | Multiplets supplied, no Yukawa prediction | Family-resolved masses and charged-current mixing with one set of couplings |
| Condensed matter, information | Positive transfer allows hidden extended modes, detector visibility supplied | Normalized extended-source matrix and lost outputs |
| Fluids and plasmas | No transport coefficients or medium equation derived | Static screening versus transverse spectral weight at fixed density |
| Astrophysics and cosmology | No dynamical metric or expansion law, lapse supplied | Stress response at nonzero wavelength and independent lensing under the same source |
