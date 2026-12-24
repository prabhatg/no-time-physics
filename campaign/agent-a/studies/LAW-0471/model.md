# From a boundary to a causal test

## The single-use rule

Take an oriented three-port junction. Rotation settings are bit labels, for example two degenerate path encodings. There is no Hamiltonian derivation. A deterministic local truth table $f$ applied at every vertex to its next two outgoing signs, in cyclic order, produces an incoming flag. Demand no flags on either uniform configuration and just one on each mixed configuration. Then $f(0,0)=f(1,1)=0$ and $f(0,1)+f(1,0)=1$. The two choices are mirror orientations. Choose the rising transition. This selects the **known** AF/BW function $F(U)$ for $U=(X,Y,Z)$. A flag is a record of a boundary, not creation of a particle from vacuum. If one token is supplied, a fourth internal state must retain it on the 000 outcome. Physical energy, switching work, reference generation, entropy disposal and angular momentum of the controller need their own ledgers.

Write $K r=(r_B\oplus r_C,r_C\oplus r_A,r_A\oplus r_B)$ and $U=x\oplus K r$, now using x for a vector. The environment samples the three references and makes the indicated input relabeling. An intervention at lab i is an arbitrary stochastic map from its incoming reference and flag to an outgoing bit. In the scoring instrument the outgoing bit is a fresh choice, the incoming flag is reported. The references are independent of the choices. They can be delivered in advance. No site receives the other two references through the recorded ports.

For each fixed r, any deterministic response reduces to one of four unary Boolean maps per lab after absorbing the translations. The fixed-point equation $U_i=g_i(F_i(U))$ has exactly one solution for each of the 64 triples of maps. [Enumeration](junction.py) checks all eight sectors. [Z3](solver.py) separately rules out both zero and multiple solutions. This is the normalization criterion for a classical process. Convexity covers local stochastic maps. A diagonal quantum representation follows by reading and writing in the classical basis. The deterministic function is already noncausal before the references are added.

## Why two sites see nothing distinctive

Condition on $r_A,r_B,x,y$. The missing $r_C$ toggles both X and Y. The fresh z makes Z independent and fair. Therefore $P(a=1)=P(b=1)=1/4$ and $P(a=b=1)=0$. Thus the flag pair has probabilities $(1/2,1/4,1/4,0)$ in binary order, exactly as for a shared uniform choice of no flag or one of three flags. Rotate the labels for the other pairs. These probabilities are **not** products. What is hidden is the difference between two laws. Giving a pair the missing reference, leaking a setting, conditioning on another output, or changing the setting protocol can reveal it. [All atoms](junction.log) give total variation 0 at orders one and two, 3/4 at order three.

## Frozen causal inequality

Score a win when the full flag pattern equals $F(U)$. Allow hidden common causes, unlimited earlier-to-later communication, a random first party, arbitrary entanglement and adaptive choice of later order. Assume a first localized operation exists in every history, its identity is independent of the still fresh settings, and future settings cannot influence its output distribution. In a fixed acyclic light-cone structure choose any first site in a topological ordering. A spacelike triangle with entangled sources also obeys this marginal condition by trace preservation at the other sites. No factorization of the three quantum outcomes is needed. Condition on all references, history, the first identity and its setting. We can give the causal rival all references before the settings.

If the first flag is 1 with probability p, the four equiprobable remaining settings cap the joint win probabilities by $1-p,p,1-p,1-p$ in cyclic order. Thus

$$
P(\mathrm{win})\le (3-2p)/4\le3/4.
$$

[Lean](Work.lean) proves the conditional step and weighted averaging. The inequality also holds after ordinary expectation over continuous shared randomness. A first site A always reporting zero can choose B next if $X=0$ and C next otherwise. That site can report zero and the last knows its target. The first is correct in six rows out of eight. This proves tightness. With a predetermined order the maximum is five rows by [enumeration](causal.py) and Z3.

This rules out the localized class at unit score. It does **not** rule out all descriptions on a fixed metric. For instance, read all three choices early, send them and the references to one processor, then deliver the three flags late. This reproduces the full scoring table and violates the single-event assumption. A bath that knows only the references cannot implement this trick. A sequential random rotation protocol considered before the [lock](gate.md) already admits such a causal description without any violation. A middle pulse can hide an ordinary transmitted signal until the pulse is revealed.

## A sharper exploratory statistic

Restrict attention to the three logical settings 001, 010, 100. Any first site has identical local input 0 in two of these rows but must report opposite outputs. Therefore the sum of the three conditional win probabilities cannot exceed 2. Each setting retains its original random preparation. Specify the stratum before reading outputs and report the unconditional score too. On the line

$$
Q_v(j\mid U)=v\,{\bf1}_{j=F(U)}+(1-v)/4,
\quad j\in\{000,100,010,001\},
$$

the inequality gives $3(1+3v)/4\le2$, or $v\le5/9$. This differs from the original score threshold $2/3$ in visibility units. The input conditioning cannot replace the locked trial outcome.

To show sufficiency, label the four outputs by 0 through 3 in the displayed order. [causal.log](causal.log) gives nine equally weighted deterministic adaptive strategies for $5/9$, one digit per setting in lexicographic order. Add shared noise to go lower. The uniform-reference raw law is generated by first sampling r and implementing the strategy with local input translations. Conversely any simulation can be conditioned on r when r is a genuine prior reference. Our assumption excludes manufacturing references from later choices.

For the fixed-order mixture enumerate all six orders. For each first bit value, set the first flag, the second flag for each of its two inputs and the last for each pair of other settings. For the adaptive case separately choose the second identity at each first input. Positive mixtures cannot put weight on a strategy ever emitting two flags since the target assigns that event zero probability. Removing duplicate tables gives 2,908 fixed and 4,852 adaptive rows. For one-hot encodings H of these tables and $d=Q_1-Q_0$, solve $H^T p-vd=Q_0$. Normalization follows by summing any four entries for one setting. The recorded dual y obeys $Hy\le0$, $d\cdot y=1$ and $Q_0\cdot y=-v_{\max}$. Both the mixture and all dual inequalities are verified as fractions. The fixed-order limit is $3/7$. These statements concern simulation of the observed table. A random adaptive strategy realizing that table need not implement the same feedback interfaces.
