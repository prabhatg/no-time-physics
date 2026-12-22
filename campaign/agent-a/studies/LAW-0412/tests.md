# Measurements and decision rule

## Locked comparison

The [freeze](freeze.md) precedes the new numerical outputs. The measurements, previous fits and the possible determinant objection were public. No blind discovery or parameter inference is claimed. [Charged inputs](data.py) reproduce LAW-0410's transcription of [Antusch et al., Table 2](https://arxiv.org/abs/2510.01312). The five-error rectangle describes uncertainty for an exclusion, not independent likelihoods. A basis rotation or a reparametrization of the two missing charged directions cannot bypass this outer set.

The [DESI DR2 BAO and CMB analysis](https://arxiv.org/abs/2503.14744) quotes a 95% upper limit of 64.2 meV under ΛCDM with three degenerate neutrinos. We use the limit as a conditional target. This is not a likelihood for arbitrary sterile production, MeV-scale states or general cosmologies. Even the joint stress bound .1325 eV exceeds .1284 eV. That doubled comparison is a sensitivity check only. It does not cover arbitrary flavor running or independent threshold corrections. The inequality also does not convert a confidence limit into odds.

The admission rule requires three predominantly active light states with sterile operator norm at most .10, both mass splittings and the mass sum. The mass sum alone prevents admission. No admitted charged configuration remains in either the primary benchmark or the specified changing-vertex domain. The conditional prediction would have used weights proportional to one half times the pass indicator of each row, and the comparator a normalized uniform observable on [0,.0642] eV. The denominator is zero. No [KamLAND-Zen](https://arxiv.org/abs/2406.11438) score, posterior, predictive p-value, Bayes factor or fitted phase is defined. Positive and null controls test the method, without gaining prior mass or new parameter credit.

## Additional laboratory check after the lock

For fixed vertices, even the larger corrections in the stipulated exponential require $m_4>1.178$ eV. This is the *largest* of the three lightest masses. Ask if three ordinary weak neutrinos at the eV scale could carry that result. [JUNO's 207.2-day sample](https://arxiv.org/abs/2609.37895) contains 8,294 candidates with mean baseline 52.5 km. The published atmospheric magnitude is 2.509 (+.027, −.025) or 2.482 (+.026, −.025) in units of $10^{-3}$ eV² with Daya Bay input. Solar is $(7.388\pm.078)10^{-5}$ eV². Either ordering permits a squared spread below .0027 eV² within three reported errors. A matching triplet would have

$$m_\beta^2=\sum_{\rm light}|U_{ei}|^2m_i^2\ \ge .99(1.178^2-.0027)\ {\rm eV}^2>(1.17\ {\rm eV})^2.$$

Orthonormal light columns with sterile amplitude at most .10 give the electron-row floor .99. Normalizing to the light electron fraction would only strengthen it. [KATRIN's five-campaign result](https://arxiv.org/abs/2406.13516) on 259 days of tritium beta data gives $m_\nu^2=-.14^{+.13}_{-.15}$ eV² and $m_\nu<.45$ eV at 90% confidence. The conventional quasi-degenerate eV interpretation fails. No extrapolation of the likelihood to the actual MeV-scale example spectra, arbitrary heavy-state production, resolved kinks or different response models is justified. The large rotating class has no corresponding universal laboratory exclusion here. Do not combine this post-lock check with the cosmological gate for a second significance.

**Power example.** For a prospective unbiased Gaussian measurement of a sum, require one-sided size .05 and 90% power between two specified point values. The required SD is the separation divided by 2.9264. Comparing .0642 and .1325 eV gives 23.34 meV. At 20 meV total SD power would be .962. This is a target for a survey plus cosmological calibration, not the achieved power of DESI, Euclid or a test of a specific survivor. The .0642 point is chosen for planning and is not a measured central value. [Calculation](gate.log).

## Challenge ledger

|Independent attack|Check and disposition|
|---|---|
|Gauge and scalar assignment|The physical reviewer rejected running a bare right mass across unbroken 3221. The triplet [component proof](physical412.md) validates the normal projection using real weak components. A left triplet defeats a premise.|
|Static vertices determine rank|False. The mathematical reviewer constructed two changing paths with the same endpoints and different ranks. [Exact checks](math412.log) include the cyclic source that saturates the half coefficient.|
|Two charged examples decide all fits|False. [Rotating proof](math412.md) plus [independent bootstrap](rotate412.md) cover a continuous domain. Both reviewers shared the old charged limits and the proposed equation, not a new likelihood or the primary spectrum code.|
|Tiny mass from iteration is physically precise|False. The example exponential checks this one operator only. Finite linear and projected controls, precision replay and an all-fit bound separate the decision from that small number.|
|Couplings below √(4π) ensure the transport bound|Unproved. The one-loop diagnostic in [gate.log](gate.log) shows why the stressed bounds are distinct. A larger transport factor is outside the test.|

Internal audits preceded publication. The later [external B review](https://github.com/prabhatg/no-time-physics/pull/875) is of 0411 only. Independent external review of 0412 is open. Results depend on a common matching convention. A counterexample with changed charged identities or a new scalar is evidence about scope, not a numerical failure of the determinant.

## What the checks certify

[Work.lean](Work.lean) verifies the squared block determinant for arbitrary finite n without an invertibility premise, rank-one congruence, two scalar product bounds, the error-to-ratio conversion and a crossed 2×2 minor. It does not formalize perturbative QFT, SVD or the differential proof. [gate.py](gate.py) uses Arb for exponentials and logs, Z3 for the Gram inequality, AM–GM, scalar exclusions and beta kinematics. [math412.py](math412.py) supplies an independent rational exponential enclosure with exact controls. [rotate412.py](rotate412.py) verifies a weaker bootstrap. [inputs.py](inputs.py) checks the earlier tabulated corners. [run.py](run.py) cross-checks the matrix exponential by a power series and the full determinant by SVD. The higher working precision shares the stored inputs, including fixed 86-digit constants. No small numerical mode in that exercise is an observed mass.
