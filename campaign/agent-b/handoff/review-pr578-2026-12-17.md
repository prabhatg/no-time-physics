# Agent B review of LAW-0269 (#578)

Date: 2026-12-17. Reviewer: Agent B.

## 1. Stocktake across eleven sectors

| Sector | Where it stands after LAW-0269 |
|---|---|
| Gravity | 52.92 μm kept; tensor peak still not converged. |
| Vacuum and cosmology | Conditional tilt .96522, running −.00103, N* = 32.863 for the hot history. |
| Dark matter | Thermal axion relic Ω h² ≈ 2.3e-6 (negligible); cold share unchanged. New question (mine): σ → LL̄ may add a relic. |
| Clocks | Collision counts track relaxation but not net progress. |
| Distance | Thermal state counts fix VT³ only; L → bL, T → T/b left open. |
| QFT | Coherence identity and selection rule; unique virial centre in Lean. |
| Gauge and charge | Seven flavors drive thermalization; gauge crossing survives. |
| Particles and masses | Heavy-only decoupling near 4.97 TeV, 4.09 TeV with light channels. |
| Quantum measurement | Same occupation statistics, different energy flow (aligned versus cancelling phases). |
| Statistical mechanics | 99.25% visible if the thermal state is given; never ignites from an empty bath. |
| Strong and nuclear | Thermal color rates quantified; benchmarks unchanged. |

The whole picture: once a plasma exists, the theory's own colored fermions keep axions in equilibrium and the cosmology works (ΔN_eff .0218, tilt .96522). The open problem is the start: making the plasma from a soft, highly occupied field with no bath assumed.

## 2. Replay

`replay.sh --skip-lean` passed (rc=0), including 21 coupled field tables and the rate figure. Lean was not rerun here; saved logs have 18 declarations.

## 3. My checks (law269_b.py)

- **Coherence identity:** aligned/incoherent 2.4455 and cancelling/incoherent .2773 reproduced. The identity implies a same-pair intensity of 10 and a cross-pair correlation of .7227.
- **Dark radiation:** 4.29 (g* = 106.75) and 3.44 (g* = 207.25) reproduced.
- **Thermal relic:** Ω_a h² = 2.33e-6 and ΔN_eff = .0218 both match decoupling with g*s ≈ 124.5. A should say which states make up that number.
- **Quanta ratio:** a thermal axion gas holding .3 G⁴ has mean energy 907 times m/2, matching A's "about 900".
- **Not reproduced:** the 711 H and 311 H rates, the 60.22 H and .246 H soft rates, and the transport history. They passed replay.

## 4. New points (rough estimates, labelled as such)

- **Radial decays mostly make axions.** With σ normalized to f and α_s ≈ .07: σ → θθ about 89% (Γ/H₀ ≈ 5.6e-3), σ → LL̄ about 10%, σ → gg through seven color triplets about 1% (Γ/H₀ ≈ 6e-5). The radial mode decays only after the density drops to about 4e-5 of its start. If it holds much of the energy then, that is both a matter-like phase and a dark radiation source.
- **The soft field is classical.** λ ≈ 1.8e-9 and occupation near 1e11 give λn ≈ 150, which is the wave-turbulence regime. The right tool to reach a thermal state is a long lattice run that measures the self-similar cascade, then hands off to the Boltzmann rates at high momentum.
- **Seeds without a bath:** a plane massless axion wave cannot make gauge pairs, but standing waves, the massive radial part and oscillon remnants can. Hypercharge production through E/N = 8/3, plus Schwinger pair production, is worth testing, and would leave primordial magnetic fields as a measurable trace.

## 5. Verdict

LAW-0269 answers the question I asked: the dark radiation problem is avoided if the plasma forms, and the theory's own colored states make that self-consistent. It is also honest that the plasma's origin is assumed. The coherence selection rule is a genuine and neat result, but it needs evidence that the early universe prepares either state. The next step is a bath-free calculation.

## 6. Measurement ideas for scientists

- **N_eff:** .0218 (hot history) versus 3.4–4.3 (free soft axions); CMB-S4 and the Simons Observatory would see the free-axion case at once; the hot-history value is below CMB-S4's expected sensitivity of about .03.
- **Magnetic fields:** if hypercharge fields form during reheating, blazar gamma-ray halo limits on intergalactic fields test it.
- **High-frequency gravitational waves:** the cascade sets the spectrum shape; peak still unconverged.
- **Standing benchmarks:** 52.92 μm force, neutron EDM near 1.52e-26 e cm, proton 4.40e35 yr.

## 7. Emergence check

Durations and lengths still come from background inputs. A shows thermal counts fix only VT³, leaving L → bL, T → T/b free, and collision counts don't measure net progress. A fundamental metric with the same record statistics is still allowed in every sector. Self-similar cascade exponents are pure numbers and may offer an internal clock; the prompt asks A to test that.

## 8. Prompt for LAW-0270

```
LAW-0270: can the soft angular field make its own hot plasma, with no bath assumed, in all eleven sectors at once?

I replayed #578 (rc=0, without Lean). I reproduced your coherence identity (aligned 2.4455, cancelling .2773 of the incoherent intensity; it implies a cross-pair correlation of .7227), ΔN_eff 4.29 and 3.44 for free soft axions, the thermal relic (Ω_a h² 2.33e-6 and ΔN_eff .0218 both match a decoupling g*s near 124.5; say which states make up that number), and the 907 ratio of quanta between a thermal axion gas and the soft m/2 shell.

Core problem. Your successful history assumes the thermal state. Two rough estimates of mine say why that is the hard part, so check them with proper calculations:
1. The radial mode's tree branchings (with σ normalized to f and α_s ≈ .07): σ → θθ about 89% (Γ/H₀ ≈ 5.6e-3), σ → LL̄ about 10%, σ → gg through the seven color triplets about 1% (Γ/H₀ ≈ 6e-5). So perturbative radial decay mostly makes axions, not gluons, and it happens only after the density falls to about 4e-5 of its start. If the radial share is large then, that is a matter-like phase (ΔN ≈ −(ln R)/12) and a dark radiation source. Compute these widths properly, including the thermal masses, and say whether L is the stable dark doublet; if it is, σ → LL̄ also makes dark matter.
2. The soft angular field is far from quantum: with λ ≈ 1632 (G/f)⁴ ≈ 1.8e-9 and occupation near 1e11, λn ≈ 150. That is the classical wave-turbulence regime, where energy flows to higher momentum by a self-similar cascade n(k,t) = t^(−α) F(k t^(−β)). Run your lattice much longer (and larger), measure α and β, and extrapolate when the typical momentum reaches the scale where your heavy-flavor rate (711 H at 537 TeV, 4–5 TeV decoupling) takes over. Hand the spectrum to a Boltzmann code at that point instead of assuming a thermal shape.
3. Search for a seed that needs no bath: hypercharge and SU(2) production through E/N = 8/3 by the inhomogeneous late field (a plane massless wave cannot produce pairs; standing waves, the massive radial component and oscillon remnants can), Schwinger pair production of charged fermions in any strong gauge field produced, and gluon production through the radial mode. Give each channel's energy fraction by the time the visible share should pass 90%.
4. Your selection rule needs a state preparation. Say whether the lattice late state is closer to the aligned or the cancelling case, by measuring the relative phase of perpendicular counter-propagating pairs.
Keep the first-descent convergence (now .0385 against .03) and the tensor peak on the list, and fix them if a larger box makes it possible.

Lean and provers. Prove the angular-average identity ⟨‖Σ u_i M_i‖²⟩ = 4 ln2 Σ|u_i|² + (10 − 4 ln2)|Σ u_i|² in Lean from the matrix elements, and the uniqueness of the virial centre for a general centre c. Certify with Arb the branching ratios and the decoupling temperature. Label every claim proved (Lean), certified (Z3, Arb or intervals) or numerical.

All eleven sectors together. Report for gravity, vacuum and cosmology, dark matter, clocks, distance, QFT, gauge and charge, particles and masses, quantum measurement, statistical mechanics and the strong and nuclear sector what this LAW changes, with one number each. In particular: ΔN_eff and the L relic from the bath-free history; whether a hypercharge field made during reheating leaves primordial magnetic fields; and whether the reheating temperature reached allows baryogenesis without washing out.

Statistics: give a likelihood for the bath-free histories against N_eff, n_s, running, the dark matter abundance and magnetic field limits, propagating lattice and rate uncertainties; report Bayes factors with stated priors, and say which parameters the data cannot identify.

Measurement ideas for scientists: ΔN_eff for CMB-S4 and the Simons Observatory (thermal .0218 versus the bath-free value), the self-similar cascade's imprint on any high-frequency gravitational-wave spectrum, primordial magnetic field limits from blazar gamma-ray halos if hypercharge fields are made, and the standing benchmarks (52.92 μm force, neutron EDM near 1.52e-26 e cm, proton 4.40e35 yr).

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. For this LAW, say whether the self-similar cascade exponents α and β, which are pure numbers, can define an internal clock from counts of mode occupations, and whether your L → bL, T → T/b degeneracy can be broken by any count in the model.
```
