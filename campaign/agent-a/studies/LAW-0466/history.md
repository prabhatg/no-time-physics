# Can the history choose the abundance?

## Charge and energy at creation

There is no intrinsic CP source in the one-coefficient portal by itself. A constant complex coefficient can be rephased away using X. Conjugate leading rates have the same squared amplitude. Starting in a symmetric state the isolated CP-symmetric model gives **zero mean bias**. This does not quantify all Standard Model loop contributions. In [Agent B's LAW-0261 comparison](https://github.com/prabhatg/no-time-physics/pull/562) a different mechanism required $9.17\times10^{-6}$ against a benchmark $2.93\times10^{-19}$. That requirement depends on the available number of events and cannot be reused as a universal constant.

A constructive preparation makes the missing resource explicit. In a finite cell let $U|j\rangle=|j-1\rangle$ and $H_R=j^2/(2I)$. A forward jump releases $(2j-1)/(2I)$, the reverse $(-2j-1)/(2I)$. Each change of one rotor unit accompanies two dark charges and one visible baryon, so $j+A$ is also conserved in this preparation. At rest require enough energy for the full outgoing state. In a cold toy with threshold one, $I=100$, $j=160$ permits 60 successive forward jumps and leaves 18 energy units above total rest cost. The reversed preparation gives −60 events. Both stop at magnitude 100 if allowed jumps complete. A symmetric ensemble gives zero. These are kinematic capacities with exact energy accounting, not transition probabilities. The direction, initial energy, density of sources and completion time are supplied. A finite rotor also has a ladder cost in a cold reaction. The bounds use the negligible-cost macroscopic reservoir limit. Requiring a heavy source quantum changes the problem.

For a gross source yield $Y_{\rm ev}$ and signed fraction $\epsilon$, $Y_B=\epsilon Y_{\rm ev}\,S_{\rm pre}(c-r)/\Delta_s$ in the two-stage model below. $\Delta_s$ denotes common entropy growth. With a design target $8.6\times10^{-11}$, no dilution and an illustrative $Y_{\rm ev}=10^{-3}$, the tuned sharp-switch example needs $\epsilon=8.54\times10^{-7}$ at $T_i/T_s=1.15$ or $2.46\times10^{-5}$ at 1.5. At 2 it would require a fraction above one. A prepared sign need not be a microscopic CP-violating coupling. It shifts the asymmetry question to the initial state. Entropy growth by 2 or 10 divides both final yields by that factor and leaves the ratio unchanged. [Rotor calculation](rotor.py) · [Results](rotor.log).

## Exact history inequality in a linear plasma

Use one comoving volume. Let $J$ denote the **net** signed transfer per time, including inverse reactions. Assume Standard Model chemical equilibration with flavor-symmetric injection, negligible chemical potentials relative to T, and no hypercharged dark spectator. Sphalerons are the hot electroweak processes which redistribute baryon and lepton numbers at fixed $A=B-L$. With relaxation rate $\Gamma\ge0$,

$$
\dot A=J,\qquad \dot D=2J,\qquad
\dot B=J-\Gamma(B-cA),\qquad
c=\frac{4(27z+77)}{333z+869},\quad z=(\langle H\rangle/T)^2 .
$$

The last formula uses the leading susceptibility approximation in [Eijima, Shaposhnikov and Timiryasov, Eq. 2.5](https://arxiv.org/abs/1709.07834), with sign adjusted for B minus L. It gives $12/37\le c\le28/79$. This is a bound within that plasma model. It does not include new electroweak matter or every low-temperature correction. After freeze-out put $\Gamma=0$.

One unit deposited at time $s$ contributes

$$
K(s)=e^{-\tau(s)}+\int_s^{t_f}\Gamma(t)c(t)e^{-\tau(t)}\,dt,\qquad
\tau(t)=\int_t^{t_f}\Gamma(t')\,dt'
$$

to the final baryon number. The positive weights sum to one. Consequently $12/37\le K(s)\le1$ for **every** source time. If $J\ge0$ and the initial charges vanish, $B/A$ is a weighted average of these K values even if J depends on the state. No assumption about a delta-function freeze-out is needed for this bound.

Let $P=\int J_+dt$, $N=\int J_-dt$ using the magnitudes of positive and negative **net** changes, and $r=N/P$. If $A=P-N>0$ and $B>0$, then $B\ge c_{\min}P-N$. For $u$ an upper bound on $2 f\bar e/m_p$ and $R>u$,

$$
r\ge\frac{R c_{\min}-u}{R-u}.
$$

At $R=5.26$ the most permissive finite bound requires at least **11.888%** reversal. Bulk binding with $c_{\min}=28/79$ needs at least **20.263%**. These are necessary amounts, with different assumptions. Initial dark charge, two signs surviving in equal numbers, different lepton reservoirs or a source changing lepton number directly invalidate the inference.

## The reverse-transfer alternative

Set $c=28/79$, assume complete processing of a forward pulse, then remove a fraction r by the inverse portal after freeze-out. At maximal bulk mass and full capture $u=m_n/m_p$,

$$
R=u\frac{1-r}{c-r},\qquad
r=\frac{Rc-u}{R-u}.
$$

In units of the initial pulse, $A=1-r$, $B=c-r$, and negative transfer removes baryons faster in fractional terms. The reference interval corresponds to $r=0.202630$ through $0.209439$. The example 103/500 lies inside. Exact integrality of the bookkeeping can be enforced by multiplying both pulse sizes by 79. This is an inverse problem with a free parameter.

Can detailed balance supply it? In a symmetric relativistic gas use susceptibility units $T^2/6$ per Weyl degree of freedom. The three Standard Model generations and one Higgs doublet give, in the B, L, hypercharge basis,

$$
M=\begin{pmatrix}4&0&2\\0&9&-6\\2&-6&11\end{pmatrix}.
$$

Contract the inverse with $(B,B-A,0)$ twice for hypercharge neutrality. Add $(2A)^2/2$ from one complex scalar with susceptibility 2. Up to a common positive normalization the quadratic free energy is

$$
2{\cal F}=\frac{59}{27}A^2-\frac7{27}AB+\frac{79}{216}B^2 .
$$

The two directional derivatives are $(79B-28A)/216$ at fixed A and $(148A+17B)/72$ along transfer $(1,1)$. Both reactions descending this free energy have only the zero joint equilibrium. With frozen sphalerons $A-B=1-c$ stays fixed. For integrated relaxation depth t measured from freeze-out and initially $A=1$,

$$
A(t)=A_\infty+(1-A_\infty)e^{-t},\qquad
A_\infty=17(1-c)/165,\qquad B(t)=A(t)-(1-c).
$$

The infinite-depth solution has negative B. The desired positive ratio occurs while passing through, with **no stationary selection**. For a very light spectator, a helicity asymmetry may itself be conserved. Storing one extra Weyl asymmetry per event adds $A^2$ to $2{\cal F}$ and changes 148 to 220. The central depth shifts from 0.24949 to 0.24350. The zero-spectator-cost case presumes rapid erasure of that extra chemical potential. Neither assumption is guaranteed by a small Majorana mass.

### The same coupling before and after freeze-out

Dimension counting for the relativistic dimension-eight interaction gives a rate proportional to $|g|^2 T^9/\Lambda^8$. Radiation expansion with fixed species gives a rate divided by H proportional to $T^7$. This ignores numerical scattering coefficients, masses and medium effects. As a controlled stress test, keep the symmetric susceptibilities through a sharp switch at $T_s$ and normalize the integrated late optical depth to $t$. With exact sphaleron equilibrium before the switch,

$$
S_{\rm pre}=\exp\left[-\frac{148+17c}{165}\ t\big((T_i/T_s)^7-1\big)\right].
$$

For the inferred $t=0.24949$ the surviving pre-switch fractions at $T_i/T_s=1.15,1.5,2$ are 0.6794, 0.02361 and about $1.43\times10^{-13}$. Strong erasure preserves neither a generic initial asymmetry nor a unique abundance. This scaling assumes a hot gas. A cold condensate has different susceptibilities. Formation and capture remain separate.

[plasma.py](plasma.py) checks the two analytic stages by integration and evolves both reactions together. In $x=\ln(T_s/T)$ take transfer mobility $7t e^{-7x}/165$ multiplying the negative numerator $148A+17B$ and sphaleron relaxation $s/(1+e^{x/w})$ multiplying $cA-B$. The code truncates that last term at $x/w=50$. Use DOP853 from $-\ln(T_i/T_s)$ to 2.5 and compare relative tolerances $10^{-8},10^{-11}$, checking the charge ledger and free-energy decrease.

|Width w|Rate s|R at same depth, $T_i/T_s=1.15$|Depth refitted to 5.36|
|---:|---:|---:|---:|
|0.003|200|5.480|0.24414|
|0.020|200|4.450|0.31564|
|0.020|40|5.864|0.23028|

These are illustrative smooth profiles, not fits to the [lattice sphaleron rate](https://arxiv.org/abs/1404.3565). The temperature of an actual injection, its bias, entropy and the release rate are uncontrolled. [Detailed histories](plasma.log).

## Independent perturbation test

For the two pulses and spatially constant masses, processing and capture,

$$
S_{Db}=\delta\ln(\rho_D/\rho_b)
=\left[\frac1{c-r}-\frac1{1-r}\right]\delta r .
$$

Fluctuations in a common amplitude cancel exactly. At the constructed example the coefficient is 5.48 per absolute change in r. Near the sharp central solution the logarithmic response to t is 0.995, giving $d\ln R/d\ln\Lambda=-7.96$ with all other parameters fixed. This is conditional on a spatially modulated coupling scale. The coefficient is not a primordial power spectrum. A relative perturbation alone is not necessarily a compensated matter mode. Correlations with curvature, radiation and the total matter perturbation are needed to use [CMB isocurvature limits](https://arxiv.org/abs/1807.06211). No ratio likelihood, isocurvature score, detector flux or empirical odds are assigned.
