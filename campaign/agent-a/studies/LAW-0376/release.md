# Let the source move

[Exploratory plan](releaseplan.md) · [Exact arithmetic](release.py) · [Output](release.log) · [Clamped counterexample](qft.md)

A polynomial contact in a source action is invisible to measurements made with that source held fixed. Making the source dynamical changes the experiment. Treating the moving parts as calibrated probes is a strong assumption. Here is a way to avoid even the gain calibration, and a failure that survives infinitely many settings.

## Load experiment

Consider a classical stable quadratic system. Release two source coordinates f into the same bath, with known conjugate forces and an adjustable quadratic load. After eliminating the equilibrated interior, the effective energy has Hessian

$$ S=\begin{pmatrix}a&c\\c&b\end{pmatrix} . $$

For example the oscillator model with the conserved label held fixed has $S=C-K^{-1}$. The fixed label shifts the mean, which is subtracted. Add independent positive known stiffnesses h and k in four settings $(i,j)\in\{0,1\}^2$. Write $S_{ij}=S+\operatorname{diag}(ih,jk)$. Output covariance is $R_{ij}=T G_{ij}S_{ij}^{-1}G_{ij}$ with thermal energy T and positive diagonal gains G. Additional readout noise and back-action must be negligible or removed. This is a static classical test.

For constant gains and temperature, two settings suffice. The difference of inverse covariances, loaded minus unloaded, is diagonal with entries $h/(Tg_1^2)$ and $k/(Tg_2^2)$. Thus both gain–temperature products are determined, and conjugating the unloaded inverse covariance by $\sqrt{T}G$ recovers S. The two-setting test fails for the scripted gain drift.

For arbitrary gains changing between settings or an unknown common bath temperature at each setting, use signed correlations $r_{ij}$. If c is nonzero,

$$
r_{ij}=-c/\sqrt{(a+ih)(b+jk)},\qquad z_{ij}=r_{ij}^{-2},\qquad
\Delta=z_{11}-z_{10}-z_{01}+z_{00}=hk/c^2 .
$$

The redundancy is $z_{11}z_{00}=z_{10}z_{01}$. Require the same sign throughout, positive Δ, strict increase of z on both axes and positive definite S. Then $c=-\operatorname{sign}(r_{00})\sqrt{hk/\Delta}$, $a=h z_{00}/(z_{10}-z_{00})$, $b=k z_{00}/(z_{01}-z_{00})$. All four correlations vanishing fixes c at zero under the model and leaves a,b unknown. Small signals make inverse squares ill-conditioned.

Predict two different experiments. The static displacement of released coordinate 2 per unit force on coordinate 1 is $(S^{-1})_{21}$. After reclamping, the first actuator's mean work on the slow unit square in the fixed-label model is $-c$. In the two rival devices and a zero-contact control these pairs are respectively $(0,0)$, $(2/15,2/3)$ and $(1/16,1/3)$. All are exact in the test. Recovering C itself requires the independently known interior response. A parallel elastic support is interchangeable with a piece of that response.

## A failed prediction even with every positive diagonal load

In the zero-cross-stiffness case let A and B denote the loaded diagonal elements. Sample the two labels with equal weight at each preparation. Conditional means are $\pm(1/A,-1/B)$, conditional variances $T/A,T/B$, cross covariance zero. Do not subtract the separate label means. The pooled correlation is

$$
r=-1/\sqrt{(TA+1)(TB+1)} .
$$

For **every** diagonal load this agrees with a single Gaussian device whose unloaded Hessian is $S+\mathbf{1}\mathbf{1}^{T}/T$, with $\mathbf{1}=(1,1)^T$. This is an equality of normalized second moments. It also permits equal full covariance through nuisance gains varying with load. With $a=b=7/3$, $T=7$, the grid estimates a released transfer of $-9/385$ when the frozen-label transfer is zero. The first consistency check expecting all resampled cases to fail the grid caught this exception. The other two resampled cases fail the redundancy test.

Two discriminators are available. The fourth cumulant of the first coordinate is $-2/A^4$ because the independent Gaussian part contributes none. Its excess kurtosis $-2/(TA+1)^2$ is gain independent and equals $-9/1352$ without load. A Gaussian has zero. At that magnitude even the rough independent Gaussian variance $24/N$ suggests about 14 million samples for five standard errors. Alternatively freeze the populations and apply a signed calibrated force. If the label re-equilibrates during the drive its weight changes and the appropriate static transfer also changes. A single time record in a conserved sector is different from the pooled ensemble here. Other non-Gaussian mixtures can match additional finite moments.

## A distinct physical realization

Use the capacitor experiment with all three mutual links set to 2 nF, all diagonals 5 nF, load steps 1 and 2 nF at the ends. Capacitor switching and settling occur between independent equilibrium records. Here the effective S is the Schur complement of the interior capacitance in nF. The ensemble of equilibrium endpoint voltages has covariance proportional to its inverse. At zero load $a=b=85/21$, $c=-8/21$ and $r=8/85$. The most heavily loaded squared correlation is $32/6731$. The grid predicts the initial voltage per pC at node four to be $8000/341$ µV before appreciable resistive discharge. A separate bandwidth calibration is needed. Parallel support of .1 nF plus the remaining positive network gives the same effective matrix. This version requires known load increments and no absolute temperature or gain for the predictor. It is separate from the frozen four-node pulse design.

The clamped subtraction constant has become accessible as part of a total effective stiffness in a different, calibrated system. Separating a fundamental contribution from a local apparatus contribution is still unresolved. Neither this test nor the four-spacelike-point test in [sub.md](sub.md) derives Newton's constant.
