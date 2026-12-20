# What is paid for and what survived

[Review #753](https://github.com/prabhatg/no-time-physics/pull/753) · [100-study audit](audit.md) · [Primary freeze](https://github.com/prabhatg/no-time-physics/commit/1165d6afe654675f41b107b22114c0d25549c49f) · [Additional design](extension.md)

## Comparison on equal data

The 22-input reference before neutrinos remains. Nothing measured here removes one of those inputs. A candidate must specify the density law, tips, shape calibration, orientation, angular normalization, phase history, gate, hopping, kinetic and elastic constants and state. In the reduced model M,I,D,K,B and, if present, C, β, λ and κ need physical determination. Units absorb combinations. There is no parameter-saving claim. Count +2 for every extra varied real coefficient on equal likelihood. Structural assumptions such as the pin or an entire unknown gain law also need justification.

Use the zero-residual target at three phases with independent 1% design errors. This is an engineering loss in units of the missing mixed response, without experimental samples. Distinguish clamped partial derivatives from derivatives under reaction. In the ideal compensation comparison the reaction is allowed to track the entire phase scan.

|Competitor|Score or cost|Decision|
|---|---|---|
|Gauge only with unit constitutive slope|4864.76|Excluded by the assigned 1% tolerance.|
|Gauge only fitted at π/2|9.054 plus 2|Fails each withheld 1% gate. Its score includes the fitted center.|
|Gauge and elastic frame at rest|0 residual for the **sum** by stationarity, +2 if K fitted|Always cancels on the relaxed path. The separate prediction of unchanged matter sensitivity fails in the minimal model.|
|Applied external balancing load|0 by definition, +6 if three independent reaction values fitted|Can also tie with a mechanically prescribed reaction. No evidence from the static zero alone.|
|Two fixed inertia choices|Tie on the entire clamped calibration with equal fitted cost|Distinct released first moments, pulse work and finite-frequency gain. A fitted κ costs two.|

The gauge-only score tests a proposed identity, while the spring and clamp explain a **different physical condition**. No combined likelihood across these experiments. In particular an external servo could reproduce the static data with a known law and need no fitted parameters. No matter-only ratio of gauge and support is identified. A signed reaction measurement on each phase setting, followed by a calibrated pulse, is more informative than the total. A trapped-ion mass comparison would need an actual mapping of the modeled energy to rest energy and a complete budget for changes to the trap and field. No precision bound on the cell is inferred from such a comparison.

## Curvature, noise and measurement

For the gated order, local layer curvature changes the phase-dependent cost g but cannot change that every active cell has the same cost. With P the activation probability at occupancy mean one, replacing conditional insertion by summed deletion changes the density variance by $(4+1.5\eta)P g^2>0$. This is stronger than a failed scan. [Derivation](curvature.md) and [raw test](curvature.log). An unbiased estimator is not automatically the operator coupled to a physical detector. The distinction between two possible statistical scores and a conserved curvature improvement is essential. Only the latter is guaranteed to preserve charges. No unique scalar amplitude α follows. The [0353 survey comparison](../LAW-0353/sky.md) remains unchanged. Its 34.25σ discrepancy pertains to the prior .02 history. No reweighting or new redshift prediction is warranted.

For a conditional physical scale use [0355's externally compensated visibility model](../LAW-0355/instrument.md). It assigns the centered shape mark to a conserved double derivative with χ=1 and assumes wide Gaussian quadrupole branches, M=10⁻¹⁴ kg, d=1 μm, R=10 μm, duration .1 s, physical ℏ,c,G and a white limit. Keeping that transfer fixed the log visibility loss scales as $g^2$. At ξ=1/6 the two admissible interior prescriptions give $9.84\times10^{-69}$ and $4.07\times10^{-69}$ in [transfer.log](transfer.log). The all-site case is invalid. These are neither observable dephasing at laboratory sensitivity nor predictions of collapse. The transfer, support and stochastic state are assumed. The detector coupling could consistently vanish. The [wave example](physical.md) shows a separate ambiguity even after exact local conservation.

## Excitations and relic check

The three classical oscillations about the positive pinned branch have frequencies .617882, 1.617979 and 1.986468 in the supplied time unit. The slowest is a hybrid with support participation, mostly angular. These modes are linearly stable. The smallest single-well excitation has no lower positive oscillator combination into which to decay in the isolated harmonic approximation. Pinning does not protect a stable cosmological species. In the clamped-shape quantum experiment, the symmetric combination and its opposite-parity partner are split by only .000991265 energy units. This is a finite coupled rotor, with no measured spatial dispersion. A parity-respecting bath could still carry away the parity. Neither an infinite-volume spectrum nor a lifetime has been established.

For illustration identify one energy unit with the previous uniform ring's 6.377 meV scale. This is an additional matching, unrelated to an actual new mass measurement. At dimensionless ℏ=.35 the harmonic energy is .216259 units or 1.37908 meV. The clamped quantum doublet gives .0063213 meV. These are different preparations and approximations. The harmonic estimate is not a proof that the quantum theory with free x has that energy. A choice of time unit inconsistent with ℏ would change the comparison. If promoted separately to one stable real boson with the [previous thermal history](../LAW-0354/review.md) and 7.52 particles per cm³, rest-mass densities give $\Omega h^2$ of $9.84\times10^{-7}$ and $4.51\times10^{-9}$. For an ultralight mode still relativistic today the rest-mass estimate does not describe total energy or cold dark matter. No production, survival, cooling or portal follows from the Hamiltonian. A different population requires additional input. The former conditional 25–40 μm portal test is still a separate hypothesis.

## Challenge ledger

|Challenge|Attack and answer|Disposition|
|---|---|---|
|Prior art|Agent B places the compact identity in the von Laue tradition. [Audit](audit.md) traces earlier campaign attempts.|No priority claim. Three exponents in 0355 counted as one harmonic scaling result.|
|Kinetic identifiability|An independent reviewer received the clamped Hamiltonian and matching requirements. [Relative inertia](rival.md) is a positive rival at every clamped angle.|Static uniqueness fails. The signed moment ratio was developed after this attack and is exploratory.|
|Local conservation|A separate physical reviewer received the mechanical model and shift prescription. [Separated pressures and conserved oblique sources](physical.md) break two distinct gravitational inferences.|Elastic cancellation alone fails. Local gravitational coupling undetermined.|
|Curvature and color|Independent calculations used the supplied 0355 cell and Agent B prompt. [Layer test](curvature.md) and [flux test](color.md) challenge the preferred ξ and string compensation.|Closed within the tested gate and fixed string tension. Intercell dynamics open.|
|Geometry calibration|An independent instrument calculation used the earlier geometry family and adapted its cone code. [Cell](records.md) and [host](curved.md) experiments share assumptions with the generator.|Ratios pass at high count. Absolute scales and geometry outside the screen remain open.|
|Implementation|The main classical calculation uses the same cap decomposition as the disclosed rival, with an analytic polynomial integral. The quantum recomputation uses another kinetic matrix construction and the same eigensolver.|Agreement is partly correlated. The analytic identities supply an independent check.|
|Formal checks|[Lean](Support.lean) proves 48 conditional statements including coordinate testing, split algebra, the variance sign and spectral reductions. [Z3](gates.py) checks exact real constraints and finite stencils.|No kernel proof of the analytic Hilbert-space limit, dynamical gravity or numerical error outside the stated enclosures. The small algebraic SAT cases only test feasibility.|

The main protocol was committed before main scoring. Extension and reviewer designs were fixed locally with separate chronology. Agent B independently reviewed 0355. It has not certified this study. The full gravitational action, causal front speed, continuum scalar renormalization, support preparation and record reset costs remain open. No manuscript release.
