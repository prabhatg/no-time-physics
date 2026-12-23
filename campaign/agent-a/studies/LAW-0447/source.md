# What a source has to do

## Can a density load the two channels?

For spin two, the long-wavelength storage can be represented as a symmetric trace-free tensor $Z=E+iB$. Its generator is the symmetrized curl. Equality of the action of the curl on either index would imply zero divergence in vacuum, since their antisymmetric difference is dual to the divergence for a trace-free tensor. Compression gives the **average**, not that equality. The latter would be an extra constraint.

A compact rotation-equivariant scalar source has no constant map into spin two. With parity and isotropy its first analytic vertex is proportional to $k_i k_j-\delta_{ij}k^2/3$. A local source exclusively in the limiting transverse plane would already have to vanish at zero since the planes for all directions have zero intersection. [LAW-0442](../LAW-0442/README.md) discusses the higher derivative cost. The extreme static resolvent is only of order $1/k$. The unwanted m=0 channel looks more promising. Its gain is $1/(1-\cos\theta)\sim2/|p|^2$. Yet two reciprocal scalar vertices contribute $O(p^4)$ together, leaving $O(p^2)$ exchange. Even a directly injected m=0 record has relaxation time $2/|p|^2$ cycles, compared with $O(1/|p|)$ for a crossing. [Output](ports.log) shows 13,280 cycles at a 512-hop wavelength. Thus no Newton pole for this specified analytic, isotropic scalar loading of storage alone. Additional constrained variables can change the conclusion.

## Conditional reconstruction from conserved currents

Here is the exact target if extra dynamics enforce the missing identities. Use $c=1$, supplied Euclidean spatial contractions, ordinary commuting derivatives and a symmetric stress with $\dot\rho=-\nabla\cdot j,\ \dot j=-\mathrm{div}S$. Write $H=\mathrm{curl}$, $D=\mathrm{STF}\,\nabla$, $C$ for symmetrized curl on a tensor, and $L$ for divergence. STF means symmetric and trace-free. Then $LC=HL/2$ and $LD=\Delta/2+\nabla\mathrm{div}/6$.

Postulate a linear, isotropic, parity and time-reversal respecting first-derivative response with fixed vacuum generator. For arbitrary stresses the allowed terms in this class are

$$
\dot E=CB+a\dot S_{\rm TF}+bDj,\qquad \dot B=-CE+c CS,
$$
$$
LE=d\nabla\rho+e\nabla\mathrm{tr}S+fLS,\qquad LB=gHj.
$$

Requiring preservation gives $f=a$, $e=-a/3$, $b=g$, $d=-2g/3$, $c=a-2g$. For example after subtracting $a S_{\rm TF}$, matching the $\Delta j$ terms gives $b=g$, the gradient terms give $-d=g/2+b/6$, and the magnetic equation gives $-g=(c-a)/2$. The constraints must hold initially. Neither the initial preparation nor their exact conservation follows from port attenuation.

Use the shifted E (so $a=0$), calibrate the static density tide to $4\pi G(\hat k\hat k^T-I/3)\rho$, and put $\kappa=4\pi G$. Then $g=-\kappa$. For Fourier convention $\exp(i\mathbf k\cdot x-i\omega t)$ the resulting tide with the usual local trace completion is

$$
R=E-2\kappa S_{\rm TF}+\kappa I(\rho+\mathrm{tr}S)/3,
$$
$$
R=\frac{\kappa}{k^2-\omega^2}\left[
(\rho+\mathrm{tr}S)\mathbf k\mathbf k^T
-2\omega(\mathbf k j^T+j\mathbf k^T)
+\omega^2(2S+I(\rho-\mathrm{tr}S))\right].
$$

The trace is a local choice, fixed here to the metric response. For a second conserved stress $(t,l,Q)$ use $\mathbf k^T Q=\omega l^T$, $\mathbf k\cdot l=\omega t$. Contraction in temporal gauge $h_{ij}=2R_{ij}/\omega^2$ then gives

$$
\frac{(k^2-\omega^2) R:Q}{\kappa\omega^2}
=2(\rho t-2j\cdot l+S:Q)-(\mathrm{tr}S-\rho)(\mathrm{tr}Q-t).
$$

This is the [previous numerator](../LAW-0446/gravity.md) derived here by conditional compatibility rather than by matching boosts. [Independent Fourier solves](sources.py) check the two constraints, tide and numerator on 256 stress pairs with seed 44711 and $|\omega/k|\in\{.3,.8,1.2,1.7\}$ to $10^{-9}$. The initial implementation omitted the isotropic $I(\rho-\mathrm{tr}S)$ term in the direct curvature comparison. The trace check caught the error. Restoring the term leaves all input cases unchanged.

**Residual ambiguity.** Filtering every source by $1-\lambda\ell^2\Delta$ preserves conservation. For static compact sources the extra two derivatives cancel the static inverse Laplacian, changing only contact terms outside of which the calibrated field agrees. On the wave pole the vertex changes by $1+\lambda\ell^2 k^2$. With reciprocal loading at both ends the factor is squared. The ratio of static to radiative coupling is fixed only in the specified lowest-derivative class.

## Energy is the missing physical test

For one transverse trace-free (TT) Fourier mode $C^2=k^2$. The shifted variable obeys $\ddot E+k^2E=2\kappa k^2S_{\rm TT}$. Define strain $h=2E/k^2$ and $B=C\dot h/2$. Thus $\ddot h+k^2h=16\pi G S_{\rm TT}$ and the local physical tide is $-\ddot h/2=E-2\kappa S_{\rm TT}$. The positive curvature norm $W=(E:E+B:B)/2$ obeys $\dot W=8\pi G S:\dot E$. But mechanical work for strain coupling $h:S/2$ requires

$$
H_{\rm rad}=\frac{W}{8\pi G k^2}=
\frac{\dot h:\dot h+k^2 h:h}{64\pi G}.
$$

This is nonlocal in curvature alone, consistent with [curvature-energy work](https://arxiv.org/abs/2502.00515). A local quadratic store calibrated at $k_0$ misses mechanical work by a factor four at $2k_0$. An analytic finite-range quadratic form cannot equal $1/k^2$ near zero. Eliminating regular gapped auxiliaries by a Schur complement preserves analyticity. Additional potentials, gapless modes or constrained inversion have a real cost. The [two-mode bench](lab.md) measures a consequence. Positive port norm by itself cannot be substituted for this Hamiltonian.

## Local gates after Agent B #947

|Requirement|Decision|
|---|---|
|Two tensor polarizations|Two exact generic lossless channels, but extra modes survive finite continuum flights. Fails the preparation-independent test.|
|Newtonian attraction and γ=1|Absent for the bare reciprocal scalar vertex. The conditional conserved-source closure gives the linear metric ratio 1.|
|Preferred-frame parameters zero|No derivation. Cubic order selects axes and a clock. Do not inherit PPN values from the linear numerator.|
|Free fall and unlike clock bounds|No dynamical atoms, gauge charge, rest-energy accounting or common composite acceleration. These gates remain open.|
|Light and gravity|Extreme phases agree at equal momentum. Fixed-frame birefringence fails [the photon comparison](walk.md).|
|Microscopic scale|No derivation. The inherited benchmark is much smaller than the old potential scale.|
|Binary radiation|With the extra strain work and periodic conserved weak source the standard linear quadrupole law follows. The bare rule gives no binary orbit or decay rate. [Double Pulsar](https://arxiv.org/abs/2112.06795) verifies GR's quadrupolar description to $1.3\times10^{-4}$ at 95%. An assumed GR rate has likelihood ratio one to GR. No independent score for an undefined rate.|

No nonlinear gravitational self-coupling, positive-energy microscopic completion, or joint local pass is claimed.
