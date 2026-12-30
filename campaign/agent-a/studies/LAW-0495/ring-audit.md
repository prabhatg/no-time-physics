# Independent ring audit · A bound that survives the straight sections

I received the [gate](gate.md), without the primary numerical solution. [Reproduction](ringcheck.py) uses rounded physical constants and no fitted parameters. The periodic bound and field envelope are exploratory.

## What LEP measured

The [LEP Energy Working Group](https://arxiv.org/pdf/hep-ex/0410026#page=70), Table 20, fill 5128, gives the energy inferred from the synchrotron oscillation tune minus the nuclear magnetic resonance model as **+3 ± 21 MeV** at nominal **91 GeV per beam**. This was a LEP 2 fill with both signs of charge circulating. That beam energy is distinct from a total collision energy of 91 GeV. The tune was measured by varying voltage with stored beams at low bunch current. Sections 9.2–9.4 explain the low-energy voltage calibration, parasitic losses, radius correction, optics and correlated errors. The other five calibration fills were near 80 GeV. Combining the six as in the report gives −2.8 ± 15.8 MeV at nominal 85.2 GeV.

[Altschul, pp. 5–6](https://arxiv.org/pdf/0905.4346#page=5) recasts the energy precision as a fractional radiation sensitivity and proposes a conservative band of 0.0006. The fit fixed the conventional synchrotron loss formula. That band assumes a particular transfer function from losses to tune, undisturbed applied-field dynamics and calibration. For example, even the leading expression has $Q_s^4$ proportional to $(A^2-W^2)/E^2$ with A the effective RF work amplitude and $W\propto E^4$. Holding A fixed, a fractional energy change in this formula mimics an independent fractional loss change of $(3+A^2/W^2)\,dE/E$ to first order. Refitting A and the other terms over a voltage scan requires additional data. The reported 21 MeV is not a model-free fractional precision on W. Use 0.0006 only as the requested conditional sensitivity. It would allow an additional carried fraction at most $2.92\times10^{-6}$ on the Compton branch if ordinary radiation already accounts for the central prediction.

## Independent gross budget

In uniform bends put $x=T\gamma\beta c/\rho$. With the gate's exponential memory,
$R-1=U\cdot Y-1=(\gamma^2-1)x^2/(1+x^2)$.
The outgoing rest power $mc^2(R-1)/T$ is also the lab energy loss per lab second. The factor γ from boosting emitted four-momentum cancels time dilation between ds and lab dt. No factor of the internal clock rate R belongs in this conversion. Integrate over the bending length $2\pi\rho$. At effective bending radius 3,026 m ([LEP report, Eq. 3](https://arxiv.org/pdf/hep-ex/0410026#page=3)), a hypothetical 91 GeV fixed-energy orbit would require **412.08 GeV per turn** against a calculated Liénard reference of 2.005 GeV. The ratio is 205.554. This is the work required to maintain such motion, never an assertion that one free electron emits more than its entire available energy. The [RF team's final record, §5](https://proceedings.jacow.org/p01/PAPERS/MPPH123.PDF#page=3) was 3,666 MV in 2000. Even granting this later maximum to the 1998 fill and perfect phasing, one elementary charge could replenish only 3.666 GeV per turn. An injection transient cannot continuously pay a recurrent deficit. This comparison concerns stored reference orbits, with no estimate of efficiency per injected particle.

## Exact bound with a varying energy

Could the straight sections or rapidly changing fields remove the discrepancy? Consider any closed periodic orbit of length C and period D measured in s, after memory transients. Write $U=(\gamma,p\mathbf n)$ with unit direction n and $p=\sqrt{\gamma^2-1}\in[l,h]$, $\gamma\ge g$. For any two samples, including different energies,

$$
U\cdot U'-1=(\gamma\gamma'-pp'-1)+pp'(1-\mathbf n\cdot\mathbf n')\ge l^2(1-\mathbf n\cdot\mathbf n').
$$

The first bracket is a rapidity cosh minus one. Closure gives $\langle p\mathbf n\rangle=0$, hence $|\langle\mathbf n\rangle|\le(h-l)/(h+l)$ by subtracting $2p\mathbf n/(h+l)$ inside the mean. Let $K$ be the causal exponential filter on periodic functions. Parseval gives
$\langle 1-\mathbf n\cdot K\mathbf n\rangle=\sum_{j\ne0}|\mathbf n_j|^2 (jx)^2/(1+(jx)^2)$ with $x=2\pi T/D$. Every contributing harmonic costs at least the first. Thus

$$
W=\frac{mc^2}{T}\int_0^D \gamma(R-1)\,ds
\ge \frac{mc^2}{T}g l^2 D\frac{x^2}{1+x^2}\frac{4hl}{(h+l)^2}.
$$

Use $D\le C/(cl)$ since $D\gg2\pi T$ and $Dx^2/(1+x^2)$ decreases with D in this domain. At [C = 26,659 m](https://home.cern/the-lep-story/) and even allowing $\gamma mc^2$ anywhere between 80 and 100 GeV, this requires **at least 173.37 GeV per turn**, over 47 times the RF record. A 40–120 GeV band still requires over 8.22 GeV. No small-lag expansion, uniform curvature or numerical subtraction of near-unity dot products is used.

**Mapping challenge.** The actual transported energy is $mc^2Y^0$. To relate the two bands, assume its mean is 91 GeV, positive work over a cycle is at most 3.666 GeV, no other source drives it and a smooth external Lorentz force satisfies $|\mathbf E|+c|\mathbf B|\le10^{10}$ V/m. This field envelope is a generous hypothesis, not a field map. Then $mc^2Y^0$ stays within 3.666 GeV of its mean. Set $F=TK_{\rm ext}/(mc)=RU-Y$ with $K_{\rm ext}$ the applied four-force. Its absolute time and spatial components (spatial norm) are bounded by $\epsilon\gamma$, $\epsilon=eTc\,10^{10}\ {\rm V/m}/(mc^2)$. Thus $\gamma\le \max Y^0/(1-\epsilon)=G$. At a maximum of $Y^2$, $Y^2=R$ by the memory equation. Since $R^2=Y^2-F^2$, at this maximum $R^2\le R+(\epsilon G)^2$, which bounds the maximum of $Y^2$ and consequently R everywhere by the same positive quadratic root. Using $\gamma\ge \min Y^0/(\max R+\epsilon)$ gives the narrower implied interval 87.33–94.67 GeV. A radically altered energy calibration, a nonperiodic microscopic orbit outside the envelope or a new work reservoir would require an explicit alternative account. A small charged component with the classical radiation timescale or ordinary relativistic dynamics survives the gross check.
