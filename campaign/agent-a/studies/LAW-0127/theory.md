# A forecast with an internal verdict

## The shared rule and the supplied apparatus

Every permitted interaction is a static, reversible exchange on a finite graph. Write the full Hamiltonian as

$$\mathcal H=H_{\rm bare}+J\sum_x |x\rangle\langle x|\otimes V_x-J\sum_{x\to y}h_{yx}\left(|y\rangle\langle x|\otimes U_{yx}+\mathrm{h.c.}\right).$$

A permitted edge transports a payload by an isometry on the reachable sector. Protected transfers vanish on forbidden inputs. Use the adjoints on reversal. The ideal $V_x$ vanish. The shared rule links calibration, action, reaction, information storage and the effect of measurement. The choice of edges, their strengths, the preparations and quantization remain inputs.

Take even $r\ge2$, $b=5r+1$, $p=b+d+6$, $m=d+r+1$ and $M=4(p+1)$. The launch is at site zero. All ordinary edges have weight one. The device has one cursor, a finite line of stations and no external stop or switching times.

1. On the first edge write a prediction from the extra ladder's local sign A to a charged selector. Copy A, reverse it or use a separate fair bit. A sign + predicts a charged dump. The new channel never pays the load. Its target is still uncomputed.
2. The next r edges arm independent payout selectors. The next $4r$ edges implement four phases per channel, final sign comparison and payment as in [LAW-0126](../LAW-0126/theory.md). A correct switch adds one J to the load from the stake. An error returns one. At b the initial levels $(r,r)$ have become $(2K,2r-2K)$ in J units. Only $2K>r$ permits emission of a single J into the cursor.
3. After d charged hops, four additional stations at the receiver apply the extra phases and write B. Only B controls the source rotation. One final deposit produces opposite rotor momenta and a neutral cursor at $R_0$, site p. The predictor never receives B. Both sign comparisons use prepared correlations and phase references. The model cannot forecast arbitrary independent external inputs.
4. Every $R_j\leftrightarrow S_j$ exchanges a rotor pair with an independent worker and reaction pair. Their occupied states have angular momenta $(s_h\hbar,-s_h\hbar)$ for mounting $s_h=\pm1$. A degenerate marker moves by $s_h x_*$. Each pair costs $J=\hbar^2(I_1^{-1}+I_2^{-1})/2$. Use $g=1/2$ as rung weight. Each forward exchange also applies $T_B$ below. It can redistribute an additional J within an equal-gap feed and dump pair. It never reads A, the pointer or the cursor position.
5. Only $S_0\leftrightarrow S_1$ permits departure. Its local meter writes a bit to the cursor. There is no R entrance. Both legs propagate from 1 through M and reflect. After d return links, each of r edges clears one payout channel into a private matching bank and returns selector charge to its cell. On the last clearing edge at m, the predictor compares the returned bit with its original forecast by a reversible controlled XOR on a blank verdict before transferring the extra private workspace to the bank. Depth at least m makes the verdict valid. The verdict and pointer stay outside the cleared private factor. The readout includes this validity condition. On inverse motion the bank is retrieved and the verdict undone. Continued motion permits revocation.

The initial order, tag distribution, orientation, reference, launch and statically arranged stations supply a direction. The path condition is a constraint on the contributing amplitudes. Coherent histories are never sampled individually. The generator uses $\tau=Jt/\hbar$ to evolve the apparatus. An external timer, dephasing operation and record stream supply no input to its decisions.

## Sign and energy calibration

Each sign pair uses a shared excitation and reference occupations $(j,3-j)$ with amplitudes $\sqrt{2/5}\sin((j+1)\pi/5)$ for $j=0,\ldots,3$. At fixed product Z of four fair Markov tags, neighboring reference amplitudes interfere. A sum over local occupation and overflow outputs gives

$$P(A=a,B=b\mid Z)=\frac{1+abVZ}{4},\qquad V=\cos(\pi/5),\qquad c=E[AB]=9V/25.$$

The first and third independent sign bonds give $E[Z]=(3/5)^2$. [Explicit amplitude reconstruction](readings.py) checks all 16 words. The same calibration, without refitting, sets the payout probability per channel $(1+c)/2$. Its strict-majority tail is $Q=0.5552184214433353$ at r=4. The extra sign pair is independent of all payout channels. Testing a reversed source selector leaves Q unchanged.

Take the two-state port basis $|0\rangle=|F1,D0\rangle$, $|1\rangle=|F0,D1\rangle$. For sign B set

$$q_B=\tfrac12+\tfrac14 B,\qquad
 T_B=\begin{pmatrix}\sqrt{1-q_B}&-\sqrt{q_B}\\ \sqrt{q_B}&\sqrt{1-q_B}\end{pmatrix}.$$

The meter edge applies $U|i,0\rangle=|i,m_i\rangle$ with $m_0=(a,b)$, $m_1=(b,a)$, $a=\sqrt{(1+k)/2}$, $b=\sqrt{(1-k)/2}$. Complete each first column to a real rotation. This preserves basis charges, with contrast k, error $(1-k)/2$ and overlap $v=2ab$. The primary choice is $k=4/5$. A port measurement is physical coupling to a finite pointer. No projection is inserted. All labels and hidden tags used in the alternatives are supplied in matched ready states.

After emission and l completed resets, load, stake, carrier or mechanical energy, selectors and cells sum to

$$(2K-1)+(2r-2K)+1+(r+1-l)+l=3r+1.$$

The feed pair adds one and the ladders and signals add $4(r+1)$. This totals $7r+6$ units, 34 at r=4, excluding rest energies, the support and any inactive matched spare feeds. Each private ladder transfers to a blank bank of identical spectra. The selector sign moves to the bank while its excitation goes only to the cell. The comparison signs, tag, pointer and verdict can be degenerate. A pure blank is a resource even at zero gap. Static hopping adds a spread J for an endpoint launch. External readout, manufacture, resonance tuning, a heat sink and a reusable source are outside this ledger.

## Exact reduction for arbitrary input superpositions

Pull the admission projection back through the prefix isometries. This separates a blocked chain ending at b and a passing graph as in the parent proof. Resolve the latter by the retained B label. For each B take the identity on the stem and $R_0$, $T_B$ on $S_0$, and use on the two return legs

$$W_{S_j}=U T_B,\qquad W_{R_j}=T_B^\dagger U T_B,\qquad j\ge1.$$

Identity factors are implicit. On each later link append the appropriate clearing and verdict operations. They act identically on both legs and commute with the rung because it never touches pointer or A. The B record remains at the brake. Thus every edge transports the assigned vertex frame to its neighbor, including each inverse. On the full active subspace $\mathcal H W=W(H\otimes I)$ in the common bare frame and J units. H is the scalar graph. This statement holds even for the phase and feedback meter variants. A genuine port-dependent potential, loss into a secondary channel or unequal leg operations can defeat it.

Consequently for any parameter, with $F,G$ the scalar probabilities of $S_{j\ge m},R_{j\ge m}$, valid S and R weights are QF and QG. This also holds under a common mixture. The [parent spectral bounds](../LAW-0126/transport.md) apply because $m\le p$, $p+1\ge11$ and $M=4(p+1)$. Thus $\bar F\ge5/98$ and the ordinary mean exceeds $1/64$ in intervals at least $2000(p+1)$ in τ. This is a property of the specified Hamiltonian and launch, with no physical sampling prescription inferred.

## The readable verdict

Let D and Y denote the signed dump and pointer bits, with + for 1. At every cleared S site the two port components are $\sqrt{1-q}\,m_0,\sqrt q\,m_1$. At every cleared R site they are

$$(1-q)m_0+qm_1,\qquad \sqrt{q(1-q)}(m_1-m_0).$$

The two legs give the same reduced pointer because they differ by a port unitary. Given B, $E[Y|B]=kB/2$. The predictor has no access to B or Z. The strongest local conditional forecast therefore is

$$\Pr(Y=A\mid\text{valid},A)=\tfrac12+\frac{kc}{4}=0.558249223595.$$

It holds on either leg and for every parameter of nonzero completed weight. It also holds for the joint projector ratio in a stationary ensemble prepared by pinching the launch. It never requires sampling a peak. The pointer and verdict are physical records. A later external check can compare the separated systems, with extra storage and transport. The observer has no independent present-state flag for S at home.

The mechanical interpretation changes. On S, $P(D=A)=1/2+c/4$ and $P(D=Y)=.9$. On R the current dump population is $2q(1-q)(1-v)=.15$ independent of B. The pointer still agrees with A but both A and Y match the current D only half the time. Even an ideal receipt can outlast its original cause.

## The decision a local observer should make

For a pooled valid ensemble define $w=F/(F+G)$ using the appropriate ensemble weights. Copying A predicts present D with probability $1/2+cw/4$. Guessing empty gives $1/2+.35(1-w)$. With only the original A and validity, the optimal rule switches at $cF/2=.70G$. Indeed even when A is positive the probability of a charged dump is only $w(1/2+c/4)+(1-w).15$. At the nominal dephased $w=.50178316$, the two scores are **53.6536% and 67.4376%**. A blind constant is optimal among functions of A for this ensemble. The weights themselves depend on preparation and sampling. With unrestricted sampling the model supplies no unique pooled decision. Directly measuring the remote marker would change the information budget.

Success on a returned meter can thus coexist with failure to improve a practical prediction. This distinction motivates the [next comparison](next.md).
