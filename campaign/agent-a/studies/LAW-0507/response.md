# Does keeping the magnitude of the exchange help?

[Original rule](flux.md) · [Extension record](extension.md) · [Periodic cells](vacuum.py) · [Cell results](vacuum.log) · [Square-root response](response.py) · [Output](response.log) · [Random fields](links.py) · [Raw cases](links.log) · [Weight analysis](measure.py) · [Results](measure.log)

## One change and its cost

The sign projection discards all singular values of B. After the flat-field failure, keep them once,

$$
 D_m^\star=D_mR=aR+bB,\qquad
 \det D_m^\star=\det D_m\,|\det B|.
$$

There is no fitted power, mass adjustment or independent plaquette term. It uses the same matrix B twice in the sense that both factors are functions of the supplied hopping. This choice is a different measure. A linear redefinition of Grassmann variables with its compensating Jacobian would have changed nothing. The added determinant has precedents in [gap domain-wall fermions](https://arxiv.org/abs/hep-lat/0606014) and [suppression of small Wilson modes](https://arxiv.org/abs/hep-lat/0607020). Those simulations include other gauge weights and often different powers or regulators. No priority is claimed for the approach.

At a smooth free zero, $R=1+O(p^2)$, so the added factor preserves the leading dispersion. It does **not** automatically preserve the usual local chiral transformation on the original spinors. Where R is invertible it can be pushed onto one Grassmann variable, making the transformed generator involve $R^{-1}$. At the singular stripe a vector in the null space of B is a null vector of $D_m^\star$ even with a positive m. Close to that point $\sigma_{\min}(D_m^\star)\le2\sigma_{\min}(B)$. Consequently the determinant suppresses this crossing but the propagator can enhance it in a correlation. On the critical momentum line of [kernel.md](kernel.md) the square root has an eigenvalue $|\sin k|+O(|k|^3)$ with a nonzero limiting projector. Its cusp gives a projected power-law tail (order $1/n^2$). The analytic B term cannot cancel the cusp. Finite tori with antiperiodic third direction still have positive weight arbitrarily close to this witness. Uniform locality is still lost.

## Two tests of vacuum stability

Use antiperiodic twists along all axes, including for the π-flux field. At every negative-plaquette background the normalized translations within a two-step Bloch cell form four anticommuting involutions after removing their momentum phase. An irreducible four-dimensional representation tensored with spin suffices for the normalized trace. The independent check used all sixteen sites in the cell. For a transverse link angle $\theta(-1)^{x_1}$ in direction 2, only the first axis doubles. Its plaquette angle is $\pm2\theta$. Define $\ell=V^{-1}\log\det D$, and estimate $K(\pi)=[\ell(0)-\ell(\theta)]/(2\theta^2)$, with an analogous definition for the revised weight.

| m | $\ell(\pi\ {\rm flux})-\ell({\rm flat})$, original | Revised | Transverse $K(\pi)$, original | Revised |
|---|---:|---:|---:|---:|
| 0 | +.101732 | −.148651 | −.013819 | +.040072 |
| .1 | +.101330 | −.149054 | −.013719 | +.040173 |

The log comparison uses L=48. L=32 changes it by under .000001. The response uses the analytic derivative at L=32. At m=0, finite differences at .02 and .01 give original −.01381725 and −.01381862 and magnitude additions .05388169 and .05388906. The two methods agree after quadratic extrapolation. Independent dense checks use L=2 and 4 for the uniform endpoints and L=4 at amplitude .2. The revised weight passes the two fixed comparisons. The tests do not prove a global maximum, reflection positivity, or stability against every variation.

For a quantitative rival, add a freely fitted elementary plaquette term to the sign-only action to match the revised response at π. Its contribution to $K(q)=\Pi_{22}(q)/[4\sin^2(q/2)]$ is constant. At $q=\pi/4$ the difference between revised and matched sign-only response is then $.072800895-.053891523=.018909372$ at L=32. For equal Gaussian errors on the difference s, log likelihood ratio versus zero is $(2y\Delta-\Delta^2)/(2s^2)$ for reading y. A combined standard error below .00536 gives approximately 90% power at two-sided size .025. Measure in an emulator with independently imposed phases, both modulation signs and an amplitude extrapolation. Include the covariance of the π calibration. A second adjustable loop can imitate the result. These are microscopic wavelengths. This test is exploratory.

### Independent wavelength derivative

For an axial Fourier mode along x write $P=B(p)$, $K=B(p+q)$, $r=|P|$, $h=|K|$ (scalar at zero background), $V=\sin p_y+i\gamma_y\cos p_y$ and $W=(\cos p_y-i\gamma_y\sin p_y)/2$. Differentiating $R^2=B^\dagger B$ gives the off-diagonal first-order term and diagonal second-order coefficient

$$
 J=\frac{P^\dagger V+V^\dagger K}{r+h},\qquad
 C=\frac{P^\dagger W+W^\dagger P+I-JJ^\dagger}{2r}.
$$

With $S=(ar+bP)^{-1}$ and $T=(ah+bK)^{-1}$ the full Hessian is the real momentum and spin trace of
$S(aJ+bV)T(aJ^\dagger+bV)-2S(aC+bW)$. Opposite shifts have equal averaged traces. The same expression at $a=0,b=1$ gives the magnitude contribution. Subtraction yields the sign-only coefficient. For $q/\pi=1/4,1/2,3/4,1$ the m=0 full coefficients at L=32 are .06532, .05014, .04243 and .04007, all positive. All four original values are negative. The long-wavelength limit has to be taken separately.

## Smooth charge benchmark

At height one [Alexandrou, Panagopoulos and Vicari, Table I, Eq. 3.4](https://arxiv.org/pdf/hep-lat/9909158#page=7) give the two background-field fermion constants −.01161402 and .01893460. The inverse propagator uses $1-\nu$ and a unit abelian charge has trace factor one versus one half. The massless K finite term is thus −2 times their sum. To compare the low-momentum *massive* determinant, the continuum difference is

$$
 K(0,m)-K(q,m)=\frac{1}{2\pi^2}\int_0^1dx\,x(1-x)
 \log[1+x(1-x)q^2/m^2].
$$

For $m\ll q\ll1$ this gives $\log(q^2/m^2)/(12\pi^2)-5/(36\pi^2)$. The small-m constant at q=0 is therefore −.02871355. The gapped magnitude factor adds .07812224 from the Wilson integrand of [0506](../LAW-0506/model.md) evaluated at mass −1, with no zero of its squared denominator. L=24 and 32 differ by less than $7\times10^{-8}$. Use $4\pi K$ for inverse alpha and the prior electron-to-cutoff ratio $0.000510999/(1.22089\times10^{19})$. The free pole and this bare ratio agree at leading order only.

| Imported spectrum | Original | Revised |
|---|---:|---:|
| Electron alone | 10.574 | 11.555 |
| Nine known charged fermions, weight eight | 74.337 | 82.191 |
| Above plus B's imposed weight 24 at $7.934\times10^{-6}$, logs only for those extra states | 134.151 | 142.004 |

Compare to [137.035999206(11)](https://doi.org/10.1038/s41586-020-2964-7). The two [B targets](https://github.com/prabhatg/no-time-physics/pull/1074), including the lepton-only $2.504\times10^{-14}$, supply the same missing logarithm by construction. Neither mass ratio follows from these actions. We include finite matching only on the explicitly assigned blocks. Counting the illustrative added thresholds as the same blocks would change the estimate again. Neither the matching prescription nor the quark thresholds include a full electroweak or hadronic calculation. The visible spectrum is a benchmark, not part of the one-electron proposal. The charge mismatch is large even before requiring an actual Coulomb phase. There is no controlled physical likelihood for these approximations.

## Fluctuating links and the photon

The sample uses independent Haar fields. Multiplying each sample by its determinant and dividing by the weight sum estimates the interacting expectation. The m=0 weight uses zero for nonzero index (log sentinel −1 million in the code). None of the 224 samples had nonzero index. The squared singular values for the massive determinant are $m^2+(1-m^2/4)\sigma_j(D_0)^2$. We checked the adjoint and unitarity identities to $10^{-9}$. A flat field, a small random angle bounded by .002 and even-side π fields are controls. For degenerate minima use the mean site density of the lowest absolute-eigenvalue subspace, rather than an arbitrary choice of basis. The participation fraction is $1/(V\sum_x p_x^2)$. The tail is the fraction of squared entries of Q at periodic taxicab separation at least L. These are operator diagnostics, not spectral masses.

| Side | Draws | Effective draws, original / revised | Weighted minimum of $|H|$, original mean | Mode fraction | Mean smallest singular value of $D_0$ | Tail |
|---|---:|---:|---:|---:|---:|---:|
| 2 | 128 | 126.6 / 29.4 | .914 | .566 | 1.791 | .02281 |
| 3 | 64 | 62.0 / 8.3 | .726 | .551 | 1.770 | .00374 |
| 4 | 32 | 30.8 / 25.9 | .700 | .497 | 1.764 | .00126 |

The last four columns pertain to the original massless measure. The revised weights apply to the same observables for comparison. They do not measure the singular values of $D^\star$ itself. The odd case with 32% of revised weight from one field fails the ESS 20 rule. Small even boxes also miss rare regions. The smallest sampled kernel magnitude on L=4 was .653. The sample does not enter a near-zero band from which to estimate localization. It cannot justify either a thermodynamic gap or a mobility edge.

As an additional probe, average the power $|\sum_x e^{2\pi i x_j/L}\sin\theta_{uv}(x)|^2/V$ over j and faces separately with and without j in the plane. A smooth transverse Maxwell field has nonzero power on planes containing j and zero on the others in the linearized limit. Contact terms and nonlinearities matter for rough phases. The L=4 difference was +.0178 ± .0260 for the original and −.0066 ± .0385 for the revision by leave-one-out errors. The .1 mass gives essentially the same results. Both are compatible with zero. The minimal accessible momentum is still $\pi/2$. Neither physical photon nor common limiting velocity follows. The [gauge audit](gauge.md) shows why shifting every integrated link is blind to the desired response. Future work needs independent boundary flux sectors, charged correlators with an explicit compensator and a volume sequence reaching small momenta. A Euclidean eigenvalue is not a detector click.
