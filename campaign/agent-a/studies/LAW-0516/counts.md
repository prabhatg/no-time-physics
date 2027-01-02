# Which records can identify photon multiplication?

## The sharp bound depends on the calibration

Use Poisson roots with mean Λ in a specified gate. Their independent identically distributed families deliver nonnegative integer K photons each to the pupil and passband before detector loss, g=E K, B=E[K(K−1)]. The whole family must be observed within the coincidence window. Each photon independently reaches at most one of two counters with probabilities a,b. For number-resolving counts, the joint probability generating function is exp{Λ[E(1−x)^K−1]}, x=a(1−s)+b(1−t). Differentiation gives

    E A = Λga,      Var A = Λga+Λa²B,      Cov(A,B_arm)=ΛabB.

For a random rate add Var(Λ)g²ab to the covariance and replace Λ by its mean. General parent counts add (Var N−E N)g²ab instead. Independent Poisson backgrounds increase shot noise. Shared background or fluctuating efficiency can add positive covariance even without births. The formulas apply to counts before saturation and dead time. Two threshold detectors require a different calculation.

For every integer k≥0, (k−1)(k−2)≥0. Thus **B ≥ 2(g−1)**. Equality holds exactly for K supported on 1 and 2. The bound is sharp there for 1≤g≤2. More generally for j≤g≤j+1, use (K−j)(K−j−1)≥0 to get B≥2jg−j(j+1). [Lean](Work.lean) verifies the first bound for any finite discrete law. Monotone convergence extends the pointwise inequality with finite first and second moments. At g=1.06 and total efficiency .40 the minimum Poisson-input Fano factor is 1.045283. The geometric law gives 1.048. This is conditional on knowing that each originally collected root delivered one photon before gain and that there are no new root directions. It is a lower bound on fluctuations in a specific calibrated experiment.

**Counterexample.** If transmission from the full set of incident directions rises from .50 to .53, the measured mean rises 6% even when K is Bernoulli and B=0. The absolute output per original root is .53. Redirecting formerly lost photons differs from duplicating photons already in the aperture. More generally, increase the number of independent incident roots by L and reduce each collection probability by L. The mean is fixed and the excess covariance from common parents falls as 1/L. At fixed source and mode, independent loss alone preserves the normalized factorial correlation. Confusing these two operations leads to the wrong prediction.

## An exact passive source rival

For the fully excited ideal donor stream let q=exp u>1, k=q−1. The pure birth process has one-root probability generating function f(s)=s/[1+k(1−s)] from the geometric law. The number of descendants has mean q, variance qk and second factorial moment 2qk. For arbitrary independent input N the output M has

    E M=q E N,       Var M=q² Var N + qk E N.

For independent thinning of Poisson seeds at efficiency η the observed Fano factor is 1+2ηk. Poisson families with shifted geometric sizes are the classical Pólya–Aeppli distribution, including [prior photon applications](https://doi.org/10.1140/epja/s10050-023-01120-6).

Allow the source brightness to fluctuate instead. Draw L from Poisson(Λq/k), independently draw L exponential intensities of mean k and add them to get I. A classical source with Poisson photon number conditional on I and transparent propagation gives

    E exp(−I x) = exp{(Λq/k)[1/(1+kx)−1]}
                 = exp{Λ[f(1−x)−1]}.

This holds at every x in [0,1]. It is an equality of probability laws, not of a few moments. Any finite counter split that routes photons independently shares it. For a thermal seed of mean μ the output generating function is (1+kx)/[1+(k+qμ)x]. The rival is off with probability k/(k+qμ) and thermal with mean k+qμ otherwise. With independent random phase per orthogonal packet the input-output states are diagonal in the chosen number basis. Equality then persists through any common measurement channel on those states. If rates are correlated, condition on the same latent variables first. Correlated marks that record genealogy across packets, a fixed source model, coherent phase references and a simultaneous donor record are outside this equality.

For equal complete records the likelihood ratio is one wherever defined. Any size-.01 test has .01 power for that pair even after common detector noise, dead time or other processing. The rival requires additional freedom in source statistics. Evidence that the source is independently known to be exactly thermal with specified correlations can remove it. Unknown classical brightness cannot mimic every heralded nonclassical preparation.

[Direct summation](law.py) compares count bins 0–128, summing 1–256 possible ancestors or intensity marks and adding the zero contribution. Twelve cases check normalization within 10⁻¹⁰ and maximum bin discrepancy below 10⁻¹¹. [Independent rational checks](packet_review.py) cover 950 splitter settings with additional thermal inputs. [Lean](Work.lean) checks the generating-function identities. The distributional interpretations are analytic.

**Temporal escape.** If the same family emits one photon now and subsequent siblings at spacings Δ longer than the observing period, the parent intervals that can contribute to the observed gate are disjoint. A stationary Poisson input then yields a superposition of independent Poisson streams with rates λP(K>j) for j=0,1,…, summing to λq. A lag scan near Δ could detect them. This requires memory and storage of energy. It limits extrapolations beyond a same-packet law.
