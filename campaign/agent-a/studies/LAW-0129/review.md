# Adversarial review · What survives?

Two independent AI reviewers received the premises and proposed predictions before the author ran the evaluators. The mathematics reviewer examined refinement, moment sufficiency, stability, compact groups and the loop estimate. The physics reviewer examined correlated links, physical transfer, recoil, phase references and the relativistic argument. The authors and reviewers share project context. Some bounds and rivals were discussed before the [design freeze](protocol.md). This is internal review. It is neither external peer review nor an empirical blind test. The continuum derivation, multiloop theorem, additional error bounds and charged-contact controls are exploratory.

## The strongest loop attack

Matching every isolated link does not imply independent increments. Use an electric form $E^\mathsf T G E$ with unit diagonal and off-diagonals $G_{12}=b,G_{13}=c,G_{23}=d$. A positive definite G generates a continuous multivariate angular diffusion with every isolated one-coordinate marginal unchanged. In the physical triangle with fluxes $(m+n,-n,-n)$ the energy becomes

$$m^2+2(1-b-c)mn+[3-2(b+c)+2d]n^2.$$

The entire neutral circulation Hamiltonian matches when $d=b+c$. At m=3 and final circulation $n-1$ the translated gap from the neutral state is then

$$6+6d(1-n).$$

The local choice $b=d=1/4,c=0$ adds $\tfrac12(E_1E_2+E_2E_3)$. This matrix is positive definite. All three single-link tests and every neutral-loop test pass. The gap is **7.5J** at n=0 and **6J** at n=1. A single apparently successful circulation test is weak evidence. At $g=4,\tau=.5$ the charged overlap magnitude falls to .77309 from unity for the zero-flux launch. [Phase diagnostic](phase.csv)

Within this class the ambiguity is sharp. Restrict the positive form to the plane of (m,n), giving $3-(1-d)^2>0$, and use $|d|<1$. Every $1-\sqrt3<d<1$ is attained by $b=c=d/2$, since $\det G=(1-d)(1+d-d^2/2)$ and the leading minors are positive. Thus the n=0 work ranges over $6(2-\sqrt3)<W/J<12$. Positivity of the joint kernel and equality of individual marginal responses do not bound it tightly enough.

**A discriminator.** Prepare the charged sectors with m=1 at opposite circulations. The electric diagonal difference in J units is $4(1-d)$. Equal magnetic expectations cancel in flux basis states. A result within ε of four bounds $|W/J-6|\le1.5\epsilon|1-n|$. [Examples](covariance.csv) This requires an independently calibrated way to prepare and identify the circulation orientation and to subtract the matter, contact and source energies.

**Attack on the discriminator.** A source-dependent term $\tfrac12\,1_{\{|m|\ge3\}}E_1E_2$ preserves all m=0,1,2 results and has a positive quadratic electric block at each m. The m=3 gap instead becomes $6+\tfrac12(n+2)(1-n)$, equal to 7 at n=0. This is a stronger rival. It violates a single source-independent response law. Exchange source materials at fixed m=3 and measure conditional mixed-link work. If arbitrary charge-dependent interactions are permitted, no finite set of lower-charge measurements proves transfer.

## Challenge ledger

| Objection | Evidence and disposition |
|---|---|
| Does unitarity or gauge symmetry force quadratic energy? | No. The previous nonlinear and cyclic square Hamiltonians are valid diagonal operators. Their angular kernels fail the required positivity. [Gram test](positivity.csv) |
| Is a positive kernel sufficient? | No. Jump generators and a Born–Infeld-type spectrum pass positivity. The independently stated no-jump premise is essential to Derivation I. |
| Do three charge levels select the next one? | Only at exact saturation in the stated class. The two [moment witnesses](laws.csv) match f₁ through f₃ and differ by 3J at f₄. A finite cycle can imitate small fluxes to finite precision. |
| Does relativity alone suffice? | No. Born–Infeld is a counterexample. The stronger unchanged light-cone premise gives a conditional Maxwell result. Equal speeds of the two polarizations alone do not suffice. |
| Can pure electric tests select the action? | No. A mixed invariant squared changes the second polarization, and a fourth power survives both tests on those backgrounds. [Continuum argument](relativity.md) |
| Is the three-step work automatically an interference phase? | No. A resonant source can cancel the phase and unobserved labels can remove visibility. Delay and phase standards are paid controls. [Reference](reference.csv) |
| Is the instantaneous map the actual autonomous motion? | No. Finite contact and intermediate evolution change completion. [Source ledger](closed.csv) · [Pulse bounds](pulse.csv) |
| Does fixed force imply the same impulse on every material? | No. A free support moves during the comparison. The two exact [recoil solutions](recoil.csv) disagree at finite time. |
| Is a second use free? | No. The matched coherent inverse restores the source and undoes the transfer. An independent second preparation repeats the 7.5J inventory, loop state, support, phase reference and blank report. Two independent copies factorize. Two overlapping attempts to use the same three-unit source cannot both remove three units without replenishment. No general interacting multi-source throughput is established. |

The most consequential remaining falsifier is a charge-dependent mixed response surviving independent source, geometry and orientation controls. It would invalidate the passage from a link law to a universal lattice interaction even with unchanged single-link statistics.
