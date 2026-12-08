# One spin, a bound pair and the order of local encounters

A protected two-spin triplet provides a physical reason why two different materials can respond to the same contact. We tested a spin-½ and a bound two-spin clock on the actual T142 routes. Each traveling instrument had a reference arm. Its complex interference amplitude records both rotation and loss of overlap with the prepared state. The signed impulses came from the competing local contacts of T142, and the same finite home detector selected the reunion ensemble. A short calibration measured three pulse areas once, using 262,144 local analyzer shots for each impulse sign or zero. The predictions used only these short records and T142's forecast of each held route's capture-weighted impulse histories. They were frozen before the new clock readouts were calculated. [Short counts](short-tomography.csv) · [Registered protocol](protocol.md) · [T142 experiment](../../../experiments/T142/result.md)

| Held observation | Isotropic binding | Binding with a hidden anisotropy |
|---|---:|---:|
| Single-spin clock, eligible receipt bins | 8/8 | 8/8 |
| Bound clock, eligible receipt bins | 7/8 | 6/8 |
| Bound clock, whole-route averages | 2/2 | 2/2 |
| Predict anisotropic pair using the protected square rule | — | 1/8 bins and 0/2 pooled routes |

The single-spin rows in the two material worlds are duplicates by design. The bound-pair failures exceeded the unchanged 0.01 tolerance on opal at receipt 6 (both materials) and receipt 7 (deformed pair). The largest matched error was 0.01115. **The frozen predictions fail the full per-bin criterion**, even though both pooled route averages pass. An exploratory replay kept the predicted event weights and replaced the three fitted angles with their exact generating values: all 16 bound readings then passed, with maximum error 0.00110. Replacing only the weights left the same three failures. These substitutions diagnose this finite calibration sample and are excluded from the primary score. [All forecasts](predictions.csv) · [Held readings](observations.csv) · [Failure ledger](scores.csv) · [Input substitution check](input-sensitivity.csv) · [Figure](figure.svg)

## Why the protected clocks agree

An almost pointlike pair couples to a spatially uniform probe through the sum of the two constituent spins. The isotropic exchange Hamiltonian J(σ₁·σ₂−1) vanishes on its triplet after subtracting the common reference energy. Every collective rotation preserves this triplet. For an arbitrary ordered product U(w) of local single-spin rotations, the bound evolution restricted to the triplet is the symmetric square of U(w). Preparing the highest-weight state gives the exact history-level amplitude identity

$$
b(w)=\langle\uparrow\uparrow|(U(w)\otimes U(w))|\uparrow\uparrow\rangle
=\langle\uparrow|U(w)|\uparrow\rangle^2=a(w)^2 .
$$

The forecaster operates on spin-½ and spin-1 matrices; the held evaluator evolves the full four-state pair with explicit finite binding. The latter also checks normalization and singlet leakage after every pulse. When consecutive oppositely signed impulses deform the material, its scalar binding acquires a quadrupole term proportional to Jz²−2/3 on the triplet. This term is invisible in every isolated pulse calibration. It breaks the square relation without moving the single-spin reading. These are conditional consequences of measured uniform constituent coupling and a specified binding symmetry. The apparatus, magnetic response, probe back-action approximation and elementary action in units of ℏ enter as inputs. A symmetry argument explains the two-spin response within this class and leaves the physical origin of the calibration open.

Order has an observable effect even in the protected material. The words '+−' and '−+' produce single-spin amplitudes with the same real part 0.85670 and imaginary parts +0.14228 and −0.14228. Any rule that keeps only counts of each pulse needs an error of at least 0.14228 for one of those two amplitudes. The registered scalar product of isolated pulse responses failed all eight single-clock receipt bins and both pooled routes. Classical uncertainty over the held histories also matters: averaging b and squaring the averaged a differed by 0.02036 (opal) and 0.02302 (indigo) even in the protected material. No scalar elapsed time that depends only on the counts is sufficient for these observations. Group-valued transport on a supplied interaction circuit is a more limited result than universal metric time. [Control words](observed-controls.csv) · [Source-word forecast](source-forecast.csv) · [Actual capture-weighted words](source-observed.csv)

## Reproduction

Run `bash replay.sh` in the published checkout with Python 3, NumPy, SciPy and Matplotlib. The script first compares its two routing inputs byte-for-byte to T142, regenerates all numerical files and the figure, and checks the digests. The three prior commits in the scoped history contain the registered dynamics, short-calibration predictions and complete held-route numerical forecast. The result commit includes the raw observed word weights and full score ledger. [Scoped Git history](history.bundle) · [Reference environment](environment.txt) · [Hashes](numerical.sha256)
