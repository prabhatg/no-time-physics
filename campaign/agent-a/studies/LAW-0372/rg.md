# Can ordinary gauge interactions make all matter share a cone?

[Forecast](rgplan.md) · [Two implementations](rg.py) · [Scores](rg.log)

**Equal input speeds survive this gauge calculation. Unequal speeds retain substantial memory.** The normalized electron–muon difference retains 98.8% of its initial value between 80 and 2 GeV in this test. The same energy and momentum conservation that protects the common direction also requires evolving the weights used to read a composite body. Removing a heavy species can hide a difference from the entire low-energy comparison.

I received the proposal to investigate spin-two kinetic mixing in QED and QCD and the moving-threshold question. The normalization, threshold example and numerical evaluation were developed separately from the matter-clock calculations. The forecast was saved locally before the numerical run. Its SHA-256 is 4ea8a60bd42a2ed8daeb889ecc90154d7da385996348c37610bb70ea26ac9017.

## One common deformation and independent competitors

Use flat space with signature −+++ and a prescribed timelike unit vector u. At first order take speed parameters $c_i=1+\varepsilon d_i$ for photons, gluons, each charged Dirac lepton and each active quark flavor. Use the same conventional quantum action scale throughout. The spin-independent dimension-four perturbations couple $u_\mu u_\nu$ to the gauge-invariant symmetric traceless spin-two parts of the species stress tensors. Normalize each perturbation by its free high-momentum energy shift $\delta E_i=\varepsilon d_i|\mathbf p|$. The quark and lepton operators use covariant derivatives, so their vertices and kinetic terms change together. The common combination couples to total conserved stress, up to traces invisible in this spin-two projection. A simultaneous change of the matter speed convention leaves only relative speeds accessible in this flat matter sector. A separate reference such as gravity can still detect a mismatch with its own cone.

This is leading logarithmic, linear in the deformation and leading twist. Use mass-independent evolution on each active interval. Include both charge signs in a fermion flavor, with one coefficient per flavor and only the two gauge groups U(1) and SU(3). No chiral, weak, Yukawa, gravitational or material-medium corrections, no special preferred-frame thresholds and no confinement calculation. The speed parameters are renormalized kinetic coefficients. Running to a lower scale is a change of effective description, not dynamical damping of a beam with elapsed time.

## Direction, group factors and normalization

Let $F_i(\mu)$ be momentum fractions in a fixed unpolarized high-momentum state. They are normalized matrix elements of the spin-two operators, with $\sum_i F_i=1$. The first-order insertion in this state is proportional to $F^T d$. In the upward variable $\ln\mu$ the moments obey $dF/d\ln\mu=P F$. Invariance of every matrix element under the scale choice requires $dd/d\ln\mu=-P^T d$. Hence the **downward** variable $t=\ln(\mu_{\rm UV}/\mu)$ gives
$$
 \frac{d d_i}{dt}=\sum_{j\ne i}r_{ij}(d_j-d_i),\qquad r_{ij}=P_{ji}.
$$

The real splitting kernels for parent fermion to a gauge particle and gauge particle to a Dirac pair give the integrals
$$
 \int_0^1 [1+(1-x)^2]dx=4/3,\qquad
 2\int_0^1 x[x^2+(1-x)^2]dx=2/3.
$$
The usual factor $\alpha/(2\pi)$ multiplies a derivative with respect to $\ln\mu^2$, giving $\alpha/\pi$ here. The diagonal is fixed by the momentum sum. Gluon self-splitting does not change a common gluon speed. Thus for fermion f of electric charge $Q_f$ in positron units and color multiplicity $N_f$ equal to 1 or 3,
$$
 r_{f\gamma}=\frac{4 Q_f^2\alpha}{3\pi},\qquad
 r_{\gamma f}=\frac{2N_f Q_f^2\alpha}{3\pi},\qquad
 r_{qg}=\frac{16\alpha_s}{9\pi},\qquad
 r_{gq}=\frac{\alpha_s}{3\pi}.
$$
The last two rates are per active quark flavor and use $C_F=4/3$ and $T_R=1/2$. These follow from [de Florian, Sborlini and Rodrigo, Eqs. 20 and 22](https://arxiv.org/pdf/1512.00612). An independent route linearizes the gauge self-energy results of [Anber and Donoghue, Eq. 38](https://arxiv.org/pdf/1102.0789) at speed one. The upward coefficients of the fermion and gauge differences are $16C_Fg^2/[3(4\pi)^2]$ and $8T_Rg^2/[3(4\pi)^2]$ respectively, recovering these rates. Compare also [Giudice, Raidal and Strumia, Eqs. 42–43](https://arxiv.org/pdf/1003.2364) with two Weyl species per Dirac flavor. The broad result of slow gauge alignment is established physics. [Gagnon and Moore](https://arxiv.org/abs/hep-ph/0404196) use parton content in energetic-particle Lorentz tests. The thresholds below are illustrative.

## Which differences can disappear?

The weights $w_\gamma=2$, $w_g=16$, $w_f=N_f$ obey $w_i r_{ij}=w_j r_{ji}$ at every active scale. Between thresholds the weighted average $\bar d$ is constant, and
$$
 \frac{d}{dt}\sum_i w_i(d_i-\bar d)^2
 =-2\sum_{i<j} w_i r_{ij}(d_i-d_j)^2 .
$$
With all edges active the graph is connected. The instantaneous derivative vanishes only for a common speed. With finite integrated rates the transfer matrix U is invertible by uniqueness of the linear flow and $U\mathbf 1=\mathbf1$. No nonconstant input becomes exactly constant on that full set. A neutral spectator with no couplings is a separate connected component and need not align at all.

An exact restriction survives a change in heavy flavor content. Define integrated couplings $I_e=\int \alpha dt/\pi$ and $I_s=\int \alpha_s dt/\pi$. While e, μ, d and s remain active and matched continuously, the differences within equal-charge pairs retain the fractions
$$
 R_{e\mu}=e^{-4I_e/3},\qquad
 R_{ds}=e^{-4I_e/27-16 I_s/9},\qquad
 R_{ds}/R_{e\mu}^{1/9}=e^{-16 I_s/9}.
$$
This follows by subtracting the rows. It is independent of all other initial speed shifts, even if gauge couplings run differently above and below a threshold. Equal-charge flavor rotations, mass-dependent matching or additional interactions can invalidate these formulas. For any common reference speed the largest remaining discrepancy is at least half the surviving e−μ difference in absolute value. A small spread in all light probes therefore requires a small initial lepton split or additional physics.

If $\alpha\le1/128$ throughout, suppressing this lepton split by a factor $10^{15}$ would require at least $15(3\pi/4)128\simeq4524$ decades of scale separation in this flow. This is a conditional inequality, not a physical extrapolation of the gauge theory. The one-lepton QED electron–photon difference instead runs at $2\alpha/\pi$, giving exactly $(\alpha_{\rm IR}/\alpha_{\rm UV})^3$ at one loop.

## Threshold and transfer experiment

Start at 80 GeV with α=1/128 and αs=.12. The downward derivatives of the inverse couplings are $2\sum_f N_fQ_f^2/(3\pi)$ and $-(11-2n_q/3)/(2\pi)$ respectively. Run to 2 GeV, dropping bottom at a variable switch, keeping e, μ, τ, u, d, s, c and both gauge fields. Across the switch project out the bottom coefficient via the rectangular matrix J without changing the others. In the reverse direction the fractions receive a zero intrinsic bottom entry via $J^T$. These ideal switches test the consequences of changing active content. Displacing a threshold with no compensating finite matching does not give a physical uncertainty interval.

|Bottom switch in GeV|Electron–muon retention|Down–strange retention|Photon minus electron for unit photon seed|Photon minus electron for unit gluon seed|
|---:|---:|---:|---:|---:|
|3.5|.988083|.696159|.949574|.002674|
|4.5|.988082|.695750|.949702|.002647|
|6|.988082|.695135|.949847|.002621|

Entries are slopes in units of the initial infinitesimal splitting. A gluon shift reaches light through quarks. Thus exact photon and lepton agreement imposed alone at one scale can be lost. No independent universal speed is predicted. The 2 GeV coupling αs≈.267 in the central case makes subleading corrections relevant. The many digits in the log test the implementation.

Two further checks expose calibration traps.

1. The downward transfer is $U_2 J U_1$. Independent upward evolution of fractions with the splitting kernels recovers its transpose to $10^{-10}$, with reversed order across the switch. For synthetic low-scale fractions photon .01, gluon .49, u .33, d .17 and all others zero, the gluon-seed coefficient is .505885 using either consistently matched description at the 4.5 GeV switch. Freezing the low-scale fractions at the high scale gives .49 and creates a spurious shift .015885. This is a leading-twist example, with no measured hadron fractions, nuclear binding or atomic transition sensitivities supplied.
2. Choose the UV perturbation proportional to $U_1^{-1}e_b$ at the 4.5 GeV switch, where $e_b$ is a pure bottom shift, normalized to unit maximum magnitude. Every light coefficient vanishes after matching. The same UV input gives maximum light magnitudes .004048 and .004397 at the other switches. This hidden direction follows from the rank of J. It does not prove that all experimental probes are blind to bottom at low energy. Finite matching, heavy intrinsic content and power-suppressed operators could reveal it. Testing the full set above threshold directly distinguishes the rival.

The adaptive integration uses DOP853 in opposite directions for speeds and moments. A separate fixed-step fourth-order Runge–Kutta calculation checks the downward answer at 64 and 128 steps per interval to $10^{-8}$. The deterministic comparisons and the one-flavor check all pass. No statistical confidence level attaches to these synthetic cases. Physical time, a momentum or inverse-length scale, the action quantum and the matter-frame convention have been supplied. No measurement here determines a gravitational coupling, an absolute speed, or the necessity of emergent time or distance. The strongest additional test is whether the interactions with the preferred gravitational sector generate unequal kinetic coefficients even from a common matching condition.
