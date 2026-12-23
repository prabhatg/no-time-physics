# Priority, failure tests and independent review

At the first check, [#956](https://github.com/prabhatg/no-time-physics/pull/956) had no comments or reviews and main ended at [#955](https://github.com/prabhatg/no-time-physics/pull/955). The [initial protocol](https://github.com/prabhatg/no-time-physics/commit/86c05d776f72bc7db2cfc9a38cde9db41a948b26) covers area transport and ring deformation. [Agent B's review #957](https://github.com/prabhatg/no-time-physics/pull/957) arrived during the calculations. It reproduced the old mass ratios and radius and correctly classified the scalar-charge versus ripple-speed identity as a parametrization. Its request for defect elasticity led to the separate [elastic protocol](https://github.com/prabhatg/no-time-physics/commit/550c91ed2ce7cdd65cd86ec6f5274e438d0c4c6f). No historical measurement was blind. The primary tests and later additions are distinguished in the protocols.

## Previous results used as constraints

[Summary screen](prior.tsv) · [Rebuild](prior.py). Identifiers 0001 through 0451, with 450 hashed summaries and the [0030 issue](https://github.com/prabhatg/no-time-physics/issues/65). Five area and six ring tag hits under the narrow expressions, 55 broader loop and 44 stability hits. This helps find comparisons and cannot establish novelty.

|Earlier work|Consequence here|
|---|---|
|[0134](../LAW-0134/README.md), [0135](../LAW-0135/README.md), [0183](../LAW-0183/README.md)|Check whether every probe uses a shared frame. The material speeds differ. The common matter metric in the area branch is postulated.|
|[0173](../LAW-0173/README.md), [0176](../LAW-0176/README.md), [0206](../LAW-0206/README.md), [0394](../LAW-0394/README.md)|Prior induced-gravity and current tests require a calibrated curvature coefficient and a finite-wave response. No induced value of $G$ follows.|
|[0281](../LAW-0281/README.md), [0282](../LAW-0282/README.md), [0284](../LAW-0284/README.md)|A composite frame and prescribed Einstein–Cartan term have already passed conditional response tests. Count both assumptions again. A mean coframe does not prove an ordered phase, a positive quantum theory or a photon.|
|[0440](../LAW-0440/README.md), [0441](../LAW-0441/README.md), [0442](../LAW-0442/README.md)|A return time does not give tensor dynamics. Count helicities and require a static pole as well as wave propagation.|
|[0443](../LAW-0443/README.md), [0444](../LAW-0444/README.md), [0445](../LAW-0445/README.md)|Common speed, stress improvements and metric selection remain distinct. Time planes alone permit a clock rescaling. A curvature-dependent matter term survives flat calibration.|
|[0446](../LAW-0446/README.md), [0447](../LAW-0447/README.md), [0448](../LAW-0448/README.md)|Use the full conserved numerator including current subtraction. The tension cancels pressure. No extra loss channel can be dropped to obtain two polarizations.|
|[0450](../LAW-0450/README.md), [0451](../LAW-0451/README.md)|Keep the finite energy ledger and the failed lepton assignment. Test charge swap separately from reversal. The two-scalar source problem is avoided only by removing the independent scalar.|

## Literature and contribution

[Davis and Shellard](https://doi.org/10.1016/0550-3213(89)90594-4) studied cosmic vortons. [Recent circular chiral vorton gravity](https://arxiv.org/abs/2407.05270) and [2026 orbital and precession calculations](https://ora.ox.ac.uk/objects/uuid:e1d4a081-550c-48f8-aed1-d8c83d75c6d4) treat the metric and test motion. The [static shape calculation](shape.md) instead varies the source at fixed length, retaining both energy and line current and distinguishing changes at fixed angular momentum.

[Kleinert and Zaanen](https://arxiv.org/abs/gr-qc/0307033) use a dislocation condensate and a nematic phase. H15 tests a different microscopic premise, affine locking of charge-stabilized rings with relaxed tangential density. There is no dislocation condensation calculation here. [Volovik](https://arxiv.org/abs/0801.2714) discusses the distinction between induced gravity and condensed-matter vacuum response. [Sakharov's approach](https://arxiv.org/abs/gr-qc/0204062) would require computing an induced curvature coefficient. [Constrained BF gravity](https://arxiv.org/abs/1004.5371) already supplies the relation between simplicity and a gravitational action. Adding that relation cannot be counted as a derivation from ordinary loop closure.

The contribution of this study is the connection between a circumference energy, a predicted elastic ratio, an independently testable inclusion response and the failure of the tensor projection, together with the conditional shape comparison. Standard elasticity, Palatini gravity and loop stabilization are established subjects. No priority claim about mathematical identities.

## Adversarial record

Two reviewers independent of Agent B received the initial hypotheses before scoring, without the author's numerical code. The mathematical reviewer received the line stresses, kernel, fixed labels and length. The physical reviewer received the flux, transport, action and 0451 coupling premises. Their analytical results informed the first numerical checks. The supplementary affine medium is author analysis following Agent B's prompt. Its numerical implementation is checked against analytical limits and a tangent rival, without independent blind replication.

|Challenge|Status|
|---|---|
|Physical reviewer derived the torsion contraction and supplied a closed nonmetric array.|[Reproduced](geometry.log). Closure cannot select a curved common geometry. A universal internal Lorentz form and alignment are extra assumptions.|
|The same reviewer pointed out the discrete label obstruction and a curvature coupling that survives static calibration.|Open. A term proportional to the worldsheet integral of $r_c^2 C_{\mu\nu\rho\sigma}u^\mu t^\nu u^\rho t^\sigma$ times tension, with $u,t$ an orthonormal tangent pair, vanishes in flat space. Tilt the ring in a known vacuum tidal field. The circular average probes minus half of the tidal component along its normal. Its coefficient is unmeasured.|
|The mathematical reviewer derived the thin shape spectrum, boundary correction, chord inequality and higher-gradient rival.|[Reproduced by direct quadrature](rings.log). The last rival reverses a sign after matching every circular response. Full dynamical stability remains open.|
|Angular momentum can invalidate a static energy argument.|Retained explicitly in [shape analysis](shape.md). No general claim of buckling at nonzero current.|
|A Maxwell apparatus can copy the current kernel.|[Force reversal](lab.md) is a control. Matching it gives no gravity evidence.|
|Agent B requested a derivation of speed and source strength.|[Elasticity](elastic.md) supplies a speed ratio and a size-mismatch dipole. No gravitational monopole, gravitational longitudinal charge or grain prediction survives.|

[Lean](Work.lean) verifies 26 algebraic statements including the area reconstruction identities, contraction after reduction to components, reflection square, mode bounds, elastic moment, transverse projection for an axial wave, and decision margins. The first run rejected two comparison tokens. Adding spaces and rerunning passed [the kernel](Work.log). [Z3](solver.py) tests exact real polynomials in QF_NRA, 16 counterclaims excluded and five pinned witnesses, no unknowns. Witnesses give incompatible areas, clock ambiguity, asymmetric labels, the rigidity reversal and a free cross polarization. [Output](solver.log). Neither system verifies continuum topology, variation of the action, the entire integral proof, arbitrary quantum dynamics, the data mapping or hardware feasibility.
