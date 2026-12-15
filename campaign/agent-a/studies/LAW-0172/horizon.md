# Does the horizon obey a fluctuation theorem?

## A candidate on one order

**CONDITIONAL construction.** Sprinkle at $\rho=\ell^{-4}$ with $\ell=1/M$ for reduced Planck mass M. Supply a finite region, orientation and a marked spacelike cut of a local horizon. On the same partial order use height for elapsed time, [enclosing intervals](distance.md) for transverse length, [causal hop kernels](matter/README.md) for retarded matter response and the [LAW-0171 one-molecule rule](../LAW-0171/links/README.md) for the interface. For each base on the specified side require exactly one future point before the cut, on the far side. Its mean density in flat four dimensions is $a_4/\ell^2$, $a_4=\sqrt3/10$. Restricting at a spacelike cut matters. It removes arbitrarily boosted pairs in the unrestricted proposal. The physical cut, matter mass, initial state, metric limit and Planck density are supplied. Event order alone does not select a bath, a horizon or a state.

**CONDITIONAL microstates.** Give each molecule n identical two-level systems with Gibbs weights $1-p,p$ at the [Gibbons–Hawking temperature](https://doi.org/10.1103/PhysRevD.15.2738) $T_H=H/(2\pi)$ in a quasi-de Sitter patch. Use nats and $\hbar=c_0=k_B=1$. A spin flip of gap E has bath entropy magnitude $z=E/T_H$, $p=1/(1+e^z)$. This is the entropy transferred in one jump, distinct from the information content of the cell. Matching the Einstein entropy fixes the **mean** per molecule
$$
c=\frac{2\pi}{a_4}=36.27598728,\qquad
n h(z)=c,\qquad h(z)=\ln(1+e^{-z})+zp.
$$
Since $h'=-zp(1-p)$, the smallest possible **identical binary register** has $n=\lceil c/\ln 2\rceil=53$ and a unique positive gap. This extra minimality principle makes a calculable model. It is not derived from causal order. Holding z constant through expansion requires a gap tracking H. Its work source is open.

| VERIFIED at fixed inputs | n | z in nats | Gap at LAW-0171 pivot, GeV | Capacity per mean entropy | Ratio to required snapshot variance |
|---|---:|---:|---:|---:|---:|
| Minimal |53|.2648913|6.598e11|.025185|25.26|
| One spare spin |54|.4179706|1.041e12|.062255|62.44|
| Larger register |60|.8820426|2.197e12|.26643|267.24|

**REFUTED as a direct snapshot.** At fixed count the modular energy variance is $n z^2p(1-p)$ per molecule. Even the smallest register exceeds $4\epsilon c$ at the pivot. Unconditioning independent Gibbs cells adds the much larger count variance of LAW-0171. The Gibbs exchange step can be small enough for a *current* while its snapshot fails. A new molecule arriving whole would change the assigned mean entropy by c, not by z. At fixed count repeated flips in a closed finite register give bounded net heat. There is no stationary positive entropy current without renewal or a driven system. Equal mean entropy permits many unequal gaps. A maximally mixed isolated d-state digit has entropy $\ln d$ but **zero** modular gap among its states. Counting a change in degeneracy by a factor d or choosing an energy exchange $E=T_H\ln d$ supplies a different model.

## Total entropy, heat and the clock

**VERIFIED path identity.** For a finite record including both endpoints let $p_F(\gamma)$ and $p_R(\gamma^\dagger)$ be normalized forward and reversed path weights with common support. Their log ratio Σ satisfies $\sum p_F e^{-\Sigma}=\sum p_R=1$. Local detailed balance at a horizon fixes the conditional forward/reverse transition ratio $e^{Q_H/T_H}$ for heat into it. Including endpoints adds the stochastic system entropy and, when present, other reservoirs and preparation terms. For a time-dependent protocol reverse the protocol too. The [finite-sum Lean proof](Transport.lean) checks the normalization step. This is the content of the [integral fluctuation theorem](https://doi.org/10.1103/PhysRevLett.95.040602).

**REFUTED in general for horizon heat alone.** Redraw a two-level system from its Gibbs distribution by an energy-preserving complete swap with an identically prepared ancilla. Start at equilibrium. Up and down transitions each have unconditional probability $p(1-p)$, with the other outcomes retained. Conditional rates obey detailed balance. With $Q_H=-\Delta E_{\rm system}$,
$$
E e^{-Q_H/T_H}=2[p^2+(1-p)^2]=1+(1-2p)^2>1
$$
for z nonzero. The minimal register gives 1.0173387 per such attempt. The missing boundary entropy cancels the heat pathwise. A genuinely isolated gravitating horizon with finite heat capacity also needs its backreaction in the entropy difference. Constant temperature is a local approximation.

**VERIFIED special cases.** A Gaussian **total** entropy increment with mean b and variance v has $\ln E e^{-\Sigma}=-b+v/2$. Thus the theorem implies $v=2b$ exactly for this law. A stationary biased ring with no change of endpoint weights and all reservoir entropy assigned to the horizon realizes the bath-only identity if the external affinity is supplied. For independent signed Poisson events with $r_+/r_-=e^z$, the cumulant generator per unit reading is
$$
K(t)=r_+(e^{tz}-1)+r_-(e^{-tz}-1),\quad K(-1)=0,\quad
b=z(r_+-r_-),\quad v=2b\,\kappa,\quad \kappa=(z/2)\coth(z/2).
$$
Therefore **microscopic reversibility alone does not fix two**. The [entropy audit](entropy/README.md) proves a strict fixed-time bound even with arbitrary correlations in a stationary finite Markov network with resolved currents and even states. A coherent energy-preserving partial swap at a **fixed contact count** instead reaches two at finite step, with different higher cumulants. A changed clock changes the ensemble. The [renewal experiment](current.md) gives an elapsed-time countermodel using memory and a partial entropy record.

**CONDITIONAL correction to a Gaussian argument.** In slow-roll Itô stochastic inflation set $D=H^2/(8\pi^2)$ and $S=8\pi^2 M^2/H^2$. In e-fold n the canonical scalar obeys $d\phi=D S' dn+\sqrt{2D}\,dW$. Consequently
$$
dS=[D(S')^2+D S'']dn+\sqrt{2D}S'\,dW,\qquad
Z=\exp\left[-\Delta S+\int D S''\,dn\right].
$$
At bounded stopping time on a compact slow-roll field interval with bounded coefficients Z is an exponential martingale of mean one. The uncompensated exponential has drift $-DS''$ times itself. Using potential slow roll, $DS''=8\epsilon_V-2\eta_V=.03795$ at the pivot, tiny compared with $b=9.529\times10^8$ but not zero. Thus even Gaussian field innovations do not establish an exact theorem for the whole moving area. This is an Itô identity under a specified coarse graining, not a proof of horizon thermodynamics.

## Gravitational coefficient and tensor test

**CONDITIONAL mean equation.** With the entropy density $\eta=a_4 c/\ell^2$, linearized focusing at a section of zero shear and expansion gives $\delta A=-\int \lambda R_{kk}\,d\lambda\,dA$. Local boost heat is $-\kappa_B\int\lambda T_{kk}\,d\lambda\,dA$ at $T=\kappa_B/(2\pi)$. Imposing [Jacobson's Clausius postulate](https://arxiv.org/abs/gr-qc/9504004) on every local Rindler horizon gives $R_{kk}=2\pi T_{kk}/\eta$. Equality for all null directions leaves a metric multiple. Bianchi and total stress conservation fix it up to a constant, hence
$$
G_{ab}+\Lambda g_{ab}=\frac{2\pi\ell^2}{a_4 c}\,T_{ab}=\frac{1}{M^2}T_{ab}.
$$
The coefficient is a consistency check because the entropy match uses G. A different c predicts a different effective G. Local boost temperature and de Sitter patch temperature have distinct generators. Identifying their entropy assignments requires local equilibrium. The volume label of LAW-0171 is one constant per history.

**CONDITIONAL scalar and tensor test.** Along the slowly rolling background $b=dS/dn=2\epsilon S$. If the *entire* adiabatic variance comes from this current, $P_\zeta=v/b^2=\kappa/(\epsilon S)$. Assume independently the two canonically normalized tensor modes in their adiabatic state, $P_t=16/S$ and $n_t=-2\epsilon$ at first order. Then
$$
r=-8n_t/\kappa.
$$
This replaces the scalar source. Adding these fluctuations on top of the usual scalar vacuum power would double count. Without a tensor state, Clausius leaves transverse gravitational waves free. The [angular gas](kinetic/README.md) explicitly changes the lightlike shear spectrum while all homogeneous linear shear measurements agree.

**VERIFIED arithmetic.** At fixed background and fixed rate b, $\kappa\le1.014$ requires $z\le .41045238$ nats for the Poisson model. That is a 1.4% **calibration test**, not a general observational upper bound on an entropy quantum. To compare fairly with one fitted amplitude, [recompute](horizon.py) the [LAW-0171 history](../LAW-0171/response.md) for each constant κ with the vacuum scalar amplitude replaced by $A_s/\kappa$. Use $\ln(10^{10}A_s)=3.044$ at .05/Mpc, $M=2.435\times10^{18}$ GeV. Values below are central leading-order computations.

| Mark | $1/\kappa$ | Matched r | Matched $n_t$ | Required $\sigma_r$ alone | Required $\sigma_{n_t}$ alone |
|---|---:|---:|---:|---:|---:|
| Gaussian |1|.003988|−.0004985|—|—|
| Minimal spin |.994193|.003965|−.00049853|7.72e−6|9.65e−7|
| $\ln 2$ |.961797|.003838|−.00049878|5.08e−5|6.35e−6|
| $\ln 3$ |.910239|.003635|−.00049920|1.19e−4|1.49e−5|

**CONDITIONAL precision targets.** For 3σ separation from the Gaussian relation require $\sqrt{\sigma_r^2+64\sigma_{n_t}^2+16\,\mathrm{Cov}(r,n_t)}<|r+8n_t|/3$. Columns take the other measurement exact. For two independent equal-error log tensor powers a decade apart, ideal errors per endpoint must be below $1.03\times10^{-5}$ for a bit or $2.43\times10^{-5}$ for a trit, after modeling running. Leading pivot running is already $-1.84\times10^{-5}$ per log k. A real test needs higher slow-roll orders, lensing, sample variance, foregrounds, scalar transfer and covariance. These precision goals are not a forecast of attainable CMB errors. All rows pass the much weaker [BK18 r limit](https://arxiv.org/abs/2110.00483).

**UNRESOLVED microscopic normalization.** Imposing the mean b by setting $r_+-r_-=b/z$ only fits the current. No law here produces that reversible bias from a changing cut. At reheating the [separate bath check](transfer.log) is more restrictive. In a Hubble ball $N=4\pi M^2/(H m)$ scalarons have available radiation entropy $S_b=4Nm/(3T_R)$ after thermalization at fixed energy and volume. Just into radiation domination $dS_H/dn=4 S_H$. The ratio is $H/(6\pi T_R)=3.7584\times10^{-10}$. One conversion of all the material cannot account for a unit e-fold's local horizon growth rate by simply relabeling thermal entropy. This compares a stock with a rate times one e-fold. It does not bound entanglement, geometric entropy or cumulative flux through a moving boundary.
