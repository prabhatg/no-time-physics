# How many addresses does a collision need?

## The strong microscopic hypothesis

Take three independently preparable orthogonal modes with the measured rotation action of spin one. The hypothesis identifies them, after a common unknown change of basis, with three distinct locations along an unresolved transport direction. Two bosons in the same external orbital interact only at the same hidden location. At an address the interaction is scalar and independent of the paths used to get there. Test this on a complete spin multiplet. It is a proposed identification of modes with addresses, not a deduction about rubidium from a commutator group.

Generalize to $m$ hidden sites and an isometric embedding $V:\mathbb C^3\to\mathbb C^m$. Put $v_s=V^\dagger|s\rangle$, so $\sum_s|v_s\rangle\langle v_s|=I$. In angular-frequency units, use the number-conserving hopping and interaction generator

$$
H/\hbar=\sum_{st}J_{st}a_s^\dagger a_t+
 \frac12\sum_s g_s n_s(n_s-1),\qquad J=J^\dagger,\quad g_s\in\mathbb R .
$$

A scalar one-body drift is immaterial. Work in a calibrated stationary subspace or switch off hopping during the pulse. The two-body contribution compressed to that subspace is

$$B=\sum_s g_s |v_s v_s\rangle\langle v_s v_s|.$$

The map from scattering lengths to angular frequencies in the common-orbital approximation multiplies by $4\pi\hbar\int |\psi|^4/m_{\rm atom}$. Use one unit system throughout a calculation. Freeze requires the same encoding for both particles, no occupied bypass modes and no rotation of the basis within the pulse. These restrictions matter.

## The three-site prediction

Let $S$ be the identity on the six-dimensional symmetric pair space, $W=\sum_i|ii\rangle/\sqrt3$ in Cartesian spin axes and $P=|W\rangle\langle W|$. Rotational invariance at zero applied field requires

$$B_{\rm rot}=bS+dP,\qquad b=a_2,\quad d=a_0-a_2$$

in length units. This follows from the singlet and quintet decomposition. Offsets proportional to $S$ are invisible to relative phases. Allow **any** such offset by varying $b$, including either sign.

Each hidden address supplies at most one rank, even after partial transpose on the second tensor factor. For the latter test extend the operator by zero on antisymmetric states, as both products and $S$ do. With $F$ the swap, $S=(I+F)/2$, $F^\Gamma=3P$, $P^\Gamma=F/3$. Therefore

|Subspace|Multiplicity|Eigenvalue after partial transpose|
|---|---:|---:|
|Scalar|1|$2b+d/3$|
|Traceless symmetric|5|$b/2+d/3$|
|Antisymmetric|3|$b/2-d/3$|

If $d\ne0$, ordinary rank is six except at $b=0,-d$, where the partial transpose has rank nine. Thus three fixed sites predict **zero splitting** under isotropy. Even allowing a common offset, [the independent audit](math-audit.md) gives operator error at least $|d|/2$ for three sites. A single amplitude is insufficient to establish that error experimentally.

The result extends qualitatively to any irreducible integer spin above zero with one address per mode. In an orthogonal address basis the interaction range is spanned by occupied diagonal squares. A nonzero invariant range must transport each such square to another diagonal square. A vector whose tensor square is diagonal has only one nonzero coordinate. A connected rotation group cannot permute a finite set of lines continuously. It would have to preserve one line, contradicting irreducibility. This gives a separate spin-two control.

## How to defeat the inference

**One preparation.** Choose a real orthogonal hidden basis whose three vectors all have projection $1/\sqrt3$ on the physical quantization axis $z$. One choice has rows $(1,1,1)/\sqrt3,(1,-1,0)/\sqrt2,(1,1,-2)/\sqrt6$, ordering $z$ first. Let $D$ project onto its three diagonal squares. Then

$$D|zz\rangle=W/\sqrt3=P|zz\rangle,\qquad DW=W=PW.$$

Thus $dD$ and $dP$ agree on the entire two-dimensional magnetization-zero sector, including the usual $00\leftrightarrow (+1,-1)_{\rm sym}$ oscillation with a quadratic Zeeman detuning preserving that sector. A common scalar is free. This is an explicit rival to interpreting the [measured splitting](data.md) as a basis-independent determination of geometry. It fails overall rotational invariance. The other magnetic sectors provide new information.

**Six sites.** With an arbitrary scalar offset the exact minimum is six. The [icosahedral construction](math-audit.md) gives $b=2d/3$ and equal couplings. The claim concerns a compressed generator. Evolution can leave the embedded three modes.

**Nine sites with a measured scalar.** If $b>0$ and $0\le d/b<3/2$, the partial transpose has rank nine. Here is an exact matching upper construction. Set

$$H_0=2b+d/3,\quad a=(1+\sqrt{1-2b/H_0})/2,\quad c=-(1+2d/(3b))/2.$$

Use phases $r=1,c\pm i\sqrt{1-c^2}$ and probabilities $p_r=-c/(1-c),1/[2(1-c)],1/[2(1-c)]$ respectively. For each cyclic ordered pair $(i,j)$ use the three rows

$$v_{ir}=\sqrt{p_r}\left(\sqrt a\,e_i+r\sqrt{1-a}\,e_j\right),\qquad g_{ir}=H_0/p_r.$$

The first phase moment vanishes and the second is $2d/(3b)$. The first ensures the isometry and removes odd cross terms. The mixed symmetric diagonal is $2H_0a(1-a)=b$. Each double-occupancy diagonal is $H_0-b=b+d/3$, and each pair-transfer entry is $d/3$. This realizes the full operator. At zero splitting the construction reduces to a qutrit symmetric design. The example at $d/b=.0107$ is an illustrative ratio, not an independent determination of $a_2$.

## A hidden cost of resolving more sites

Let $A=V\otimes V$ on symmetric inputs, $\Pi=AA^\dagger$ and $C=\sum g_s |ss\rangle\langle ss|$ before compression. Let $t_s=\|v_s\|^2\le1$ so $\sum t_s=3$. For a sudden pulse with no other evolution, the mean probability of leaving the code over a uniform pure pair input has leading coefficient

$$
\lim_{\tau\to0}\frac{\overline{p_{\rm out}}}{\tau^2}
=\frac16\left[\sum_s g_s^2 t_s^2-\mathrm{tr}(B^2)\right]
\ge \frac{(6b+d)^2/3-[(b+d)^2+5b^2]}6 .
$$

Use $\|(I-\Pi)CA\|_F^2$ and weighted Cauchy–Schwarz with $\sum_s t_s^2\le3$. For nonnegative contacts the partial transpose is positive, so if $d>0$ then $3b\ge2d$. The coefficient is at least $5d^2/9$ even with the scalar free. Here $d$ is a frequency. This is a short-time limit, not a lower bound at arbitrary duration. A protecting gap or repeated projections alter finite-time evolution.

## A sharp whole-pulse test for any number of hidden addresses

Calibrate the desired relative singlet phase to $\pi$ on independent data. The target up to scalar phase is $U_*=S-2P$. Compare it to a **single frozen pulse** with arbitrary phases $|z_s|=1$ at equal addresses. Undo the one-body encoding and count all out-of-code outcomes as failures. The return block is

$$
K=S+\sum_s(z_s-1)|v_s v_s\rangle\langle v_s v_s| .
$$

Write $w_s=t_s^2-2|\langle W|v_s v_s\rangle|^2$. Cauchy–Schwarz gives $t_s^2/3\le w_s\le t_s^2$. Therefore $0\le\sum w_s\le3$ and

$$
|\mathrm{tr}(U_*^\dagger K)|=\left|4-\sum w_s+\sum z_s w_s\right|\le4.
$$

Since $K$ is a contraction, the symmetric pure-state second moment gives

$$
\overline{\Pr(\text{correct target output per launch})}
=\frac{\mathrm{tr}(K^\dagger K)+|\mathrm{tr}(U_*^\dagger K)|^2}{6\cdot7}
\le\frac{11}{21}.
$$

The identity pulse attains equality. This extends the reviewer's three-address result to arbitrary many sites and arbitrary shot-to-shot mixtures independent of the input. It also bounds the precision of an explanation based on accidental agreement for one prepared collision. It does **not** cover a changing basis within the pulse, continuous projection, molecular intermediates, pair-dependent encoding, or additional interactions. Replacing $K$ by $\exp(-i B\tau)$ assumes away the very leakage at issue. [Test procedure](lab.md) · [Numerical constructions](contact.py) · [Output](contact.log).
