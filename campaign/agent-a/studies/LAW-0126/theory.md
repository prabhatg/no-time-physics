# One exchange model for prediction, torque and memory

The common proposal is a finite network of reversible exchanges. A transition can redistribute quantized energy and angular momentum while transporting a quantum record. This connects a phase comparison to a mechanical reading and imposes a capacity cost on clearing memory. Neither the graph nor the relative coupling strengths follow from conservation alone.

## What is prepared and what can respond

Use $r\ge2$ even channels. Each channel has two local four-level ladders, a shared signal excitation, four phase tags, signs A and B, a selector with charged and neutral sectors, a charged cell and a bank. Use spacing J. The private predictor C includes all A-side sign, comparator ladder and signal registers after comparison, the policy workspace including any random register, and the selector sign and charge. The target B, its comparator, the tags, load, stake, cell, bank, receiver and moving cursor lie outside C. The bank is inaccessible to the predictor except via the reversible transfer ports. Supply one matching bank for each channel and one return path. No fresh stream drives the device.

Prepare reference occupations $(j,3-j)$ with $c_j=\sqrt{2/5}\sin((j+1)\pi/5)$, $0\le j\le3$. The two alternatives for the signal fill the local ladders, retaining overflow in a signal bit. At phase z, summing amplitudes on coincident outputs gives

$$P(A=a,B=b\mid z)=\tfrac14(1+abV\operatorname{Re}z),\qquad V=\sum_{j=0}^2 c_jc_{j+1}=\cos(\pi/5).$$

[Amplitude check](forecast.py) evaluates both quadratures and the full four-tag distribution. The fair sign word has independent neighboring bond signs of mean $\rho=3/5$. Its product is the product of bonds one and three, hence mean $\rho^2$. A selector set to A therefore agrees with B with probability $p_c=(1+V\rho^2)/2=0.645623059$. The first sign comes from a prepared correlation. The future comparison is generated inside the model. There is no claim that an uncorrelated external event becomes predictable.

## Static generator

For vertex projectors and allowed edges use

$$\mathcal H=H_{\rm bare}+J\sum_v V_v|v\rangle\langle v|-
J\sum_{u\to v}h_{uv}(|v\rangle\langle u|\otimes U_{vu}+\mathrm{h.c.}).$$

The transport maps act as isometries on reachable payloads. Forbidden inputs have zero matrix element. The static program is a spatial arrangement of stations. Units are $\tau=Jt/\hbar$, with radians per unit action supplied by standard quantum mechanics. On resonance, $V_v=0$, bare energy is conserved separately, and the localized cursor has kinetic spread J. The following terms are all present with their adjoints.

1. The first r edges write A, choose $\sigma=A,-A,+1$ or a fair independent sign, and charge each selector from its cell. Use equal initial resources across policies. The next $4r$ edges apply four tag phases per word and perform the B comparison and settlement on the last of each four. The load gains $\sigma B$ quanta and the stake loses the same amount. Each starts at r, within levels 0 through $2r$. Every forward shift lies in range. The target has no selector input in the primary model.
2. At $b=5r$, K correct decisions yield load $2K$ and stake $2r-2K$. The edge to $b+1$ acts only for $2K>r$ and debits a single quantum to the cursor, an engineered rule protecting the starting principal at emission. It cannot undo earlier losses. The cursor goes d flight links and deposits into a pair of rotors at $p=b+2+d$. All these hopping strengths are 1.
3. Label the deposited state $R_0$. In R the original pair carries $(s\hbar,-s\hbar)$ for installed handedness $s=\pm1$. In S the original pair is at rest and a separate working body and its reaction partner carry that same pair. A two-position marker on the working assembly changes from ready to displaced, with signed displacement $s x_*$ fixed by the mounting. Use two alternative mountings. Both inertia pairs obey $\hbar^2(1/I_1+1/I_2)/2=J$ for a degenerate marker. A marker gap requires a corresponding reduction of the S rotational energy to stay resonant. This is an effective two-state mechanical exchange. The microscopic force law for the marker and a measured angle are still missing.
4. The torque term is $-gJ(|S\rangle\langle R|+|R\rangle\langle S|)$ tensored with identity on every return position $j=0,\dots,M$. It annihilates the unexcited pair sector. It reads neither the cursor nor the forecast. A separate local coupling allows the discharged cursor to leave only through $S_0\leftrightarrow S_1$. There is no $R_0\leftrightarrow R_1$. This projector fails to commute with the torque, so launch backreacts on the brake. Both legs then hop with strength 1 up to $M=4(p+1)$ and reflect. The active scalar dimension is $p+2(M+1)$. [Explicit matrices](graph.py)
5. The neutral cursor travels d links home. Entering $j=d+i$ exchanges the private workspace of channel i with its matching bank and returns the selector excitation to the depleted cell. Both legs use the identical operation. At $j\ge m=d+r$ every predictor channel is blank. Inverse motion retrieves the history. Each resetting edge needs local access to the bank, selector and cell. The remote brake term remains active.

If $l$ channels have cleared, the mechanical sector has the bare ledger

$$ (2K-1)+(2r-2K)+1+(r-l)+l=3r .$$

These are load, stake, rotor or receiver energy, charged selectors and restored cells in units of J. The comparison ladders and signals add $4r$ quanta distributed across private, target and bank registers. Prepare the bank in a fixed pure state of matching register type, with empty energy levels, clear sign registers and a definite initial charge. Transfer the degenerate selector sign to the bank and swap its excitation **only** with the cell. Passive tag states and random bits can be degenerate. [Energy cases](energy.csv) also include the blocked endpoints. A second use requires recovering the bank, mechanical assembly, load, launch, reference and all other resources. Exact coherent inversion removes the task too. No forward reset work budget for repeated use has been established.

## Why the scalar calculation suffices

Pull the orthogonal subspaces $2K>r$ and $2K\le r$ at settlement back along the prefix by its adjoints. The reachable maps are isometries and retain the sign histories, so both spaces remain orthogonal at all shared vertices. In the passing space, transport payloads from the launch to each vertex by any forward path. The only new loops are the return squares. Their maps agree because the brake acts on the receiver and the two leg operations are identical on the private systems. This change of basis removes the payload maps. The result is an active scalar graph and a blocked chain ending at b, each tensored with its payload. Bare energy on the prepared sector adds a common phase. Policy-dependent hopping, a history leak into the junction, different bank operations on the legs or nontrivial loop phase can defeat the identification.

For the projector P onto $S_j$ with $j\ge m$, this gives at every parameter and under any common mixture

$$P_{\rm joint}=Q F,\quad Q=\Pr(K>r/2),\quad F=\|P e^{-iH\tau}|0\rangle\|^2.$$

H is the active scalar matrix in J units. Dephasing means summing the squared norms after projecting onto each distinct energy, an infinite uniform parameter average. The apparatus does not sample that average. The joint observable is zero on the blocked sector even for coinciding energy levels. A joint task reading requires access to both locations, or subsequent comparison of records. No instantaneous remote measurement participates in the prediction.

The signed angular impulse in the working body is $s\hbar Q\sum_j|S_j|^2$ in expectation from rest. Its derivative is $sJQ\,2g\operatorname{Im}\sum_j\bar R_j S_j$ with scalar launch amplitudes. The reaction impulse cancels it. The current can reverse and has zero stationary mean. The joint projected impulse is $s\hbar QF$, which excludes displaced states with no completed receipt.

## Local clearing and the order claim

At the first boundary from depth zero to positive depth every walk must cross the displaced junction. Every route reaching m crosses every preceding depth. This is a statement about paths contributing to amplitudes from the ready state. It does not assign a measured history to an unobserved coherent state. A route can pass $S_0,S_1,R_1,R_2,S_2$ and continue. Hence a returned receipt alone permits revocation. The final displaced marker is separately required. [Lean path and register proofs](Receipt.lean)

For arbitrary private states entangled with an environment E, the bank transfer acts linearly on $\sum_i |i\rangle_C|0\rangle_D|e_i\rangle_E$ to give $|0\rangle_C\sum_i|i\rangle_D|e_i\rangle_E$. Here D includes the cell for the charge bit. This factors out a blank C even in superposition on the cleared sector. [Bell pair, inverse and basis test](audit.py) checks a complex example, spectator degrees and matching spectra. No global information has disappeared.

At fixed K with copy policy there are $2^r\binom rK$ orthogonal sign histories. If all are admitted as distinguishable inputs and the other output registers are required identical, the receiving environment needs at least this dimension by preservation of inner products. This is a capacity bound on the **combined** history carriers. With B retained, one cannot charge all of it to the bank. At fixed B only $\binom rK$ choices of A remain. At $r=4,K=3$ the two counts are 64 and 4. At $r=1024,K=513$ the full count needs 2043 binary slots, excluding comparator spill. [Capacity](history.csv) Even without bank access, a retained B predicts its paired A on admitted copy inputs with 82.823% probability, or 0.33827 bits of mutual information by sign symmetry. Local blankness is compatible with substantial outside knowledge.

## Limits of calibration

Independent successes give a binomial tail for Q. With only pairwise independent successes, mean $\mu=rp_c$ and variance $v=rp_c(1-p_c)$ still hold. Put $h=r/2$ and $a=\lfloor\mu+v/(\mu-h)\rfloor$. For $a<r$ the integer minorant $1-(K-a)(K-a-1)/[(h-a)(h-a-1)]$ touches the indicator at $h,a,a+1$. For $a\ge r$ use $K(K-h)/[r(r-h)]$ touching at $0,h,r$. The nonnegative weights matching normalization and both moments attain the bounds in [these cases](scale.csv). Select a uniform success subset of that size and independent fair A signs, then assign B by success. This realizes the calibrated sign pairs and keeps the whole B vector fair and independent. It may violate independent internal comparator preparation. The [parent proof](../LAW-0125/calibration.md) distinguishes these assumptions.

| r | Independent Q | Minimum Q from pairs | Blind Q |
|---:|---:|---:|---:|
| 4 | .555218 | .302432 | .312500 |
| 6 | .638230 | .372085 | .343750 |
| 1024 | effectively 1 | .989583 | .487536 |

The same positive F preserves the ordering. Four channels can lose. The two larger examples retain an advantage against the stated blind baseline. A correlated B source or transport coupled to policy changes the comparison. No large matrix diagonalization is needed for the 1024-channel bound.
