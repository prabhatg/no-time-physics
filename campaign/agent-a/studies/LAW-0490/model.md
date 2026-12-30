# What sets a common clock rate?

## A label before a clock

Give a preparation a set of allowed local completions. A vertex consumes named input records, selects a label $i$ with probability $w_i/\sum_j w_j$, then writes output records for the next enabled vertices. A conflict is a single vertex with exclusive outputs. A downstream vertex may depend on two independent outputs. Draw local randomness independently given the inputs. With single use ports, no feedback and a finite graph, induction over the parents gives the same joint law under every ordering of independent updates. There is no comparison of launch instants. Disconnected vertices have no relative order. The inputs, directed ports, weights and acyclicity are physical assumptions. They already encode dependence, so this does not derive the first arrow from undirected interaction.

The same construction can start with unordered ports and a boundary condition. Take a tree with one prepared root and exactly one incoming edge required at each other vertex. The root has no incoming edge. Outward orientation follows by depth induction. Two disconnected preparations or a loop require additional rules. In particular, on a triangle with one incoming edge per vertex both cyclic orientations satisfy the local rule and neither has an initial event. A source and a choice of allowable histories matter.

**Exact limit on inference.** At any prefix $h$ of the observable history multiply all outgoing weights by an arbitrary $s(h)>0$. Every conditional label probability and therefore every finite joint label probability is unchanged. Conversely equal positive label laws imply proportional weight vectors on each reachable history. The clock-free description has a whole function of history left undetermined. A continuous-time simulator can attach exponential holding times with those rescaled hazards and get all the same labels. For a partial order, implement separate local draws conditional on parents and hide the order of independent writes. Reporting the first of two spacelike writes on a central monitor adds a new interaction. A common time change of all competing intensities also preserves the labels if the relative intensities stay fixed until completion and completion is almost sure. A finite external stop or drifting mixture can break this equivalence.

[machine.py](machine.py) checks 27 histories including loss and all four schedules of a five-event join with duplicate readout. A correlated preparation has the same one- and two-bit statistics as independent inputs but the probability that all three gates fire changes from 1/8 to zero or 1/4 depending on parity. Equal energy can be assigned to both internal bit states. Independence is a physical resource. This is a mathematical control for coincidence, not nuclear dynamics. The ideal output is a stable copied bit with zero revocations by construction. Reversibility of a detector, reset work and a thermodynamic arrow do not follow.

## Why two clocks that agree on a lifetime can disagree on events

Introduce a **timed benchmark** with boost $\gamma=(1-v^2/c^2)^{-1/2}$ in a specified laboratory. Rest partial hazards are $\lambda w,\lambda(1-w)$ for $0<w<1$. Under motion multiply each by $r_i/\gamma$. Survival is $\exp[-\lambda A t/\gamma]$, where $A=wr_1+(1-w)r_2$. Integrating each hazard against survival gives branch probabilities. A matched serial apparatus with rest mean stage times $w/\lambda,(1-w)/\lambda$ and the same motion responses has normalized inverse mean $H$. Thus

$$
p=\frac{wr_1}{A},\qquad
\frac{p/(1-p)}{w/(1-w)}=\frac{r_1}{r_2},\qquad
H=\left(\frac w{r_1}+\frac{1-w}{r_2}\right)^{-1},\qquad
A-H=\frac{w(1-w)(r_1-r_2)^2}{(1-w)r_1+wr_2}.
$$

For two transverse carrier clocks of different speeds, insert the measured responses of the two clocks. If their rate is set by round trips in a stationary medium with arms $L_i(v)$ moving transversely to the arms and speeds $u_i>v$, elementary interception gives $r_i=\gamma L_i(0)\sqrt{1-v^2/u_i^2}/L_i(v)$. Different speeds generally split the clocks. A choice of arm lengths can undo the split. The race model assumes memoryless clicks, such as independently thinned cycles in a rare-click limit. Deterministic cycles with chosen initial phases need a separate joint phase law.

An adversary sets both responses equal to $A(v)$. Every unlabelled exponential lifetime at every speed agrees. The serial clock and labels separate them. [Independent example and three-dimensional relay analysis](math-audit.md) give $A=9/8$, $H=10/9$, $p=4/9$ versus $1/2$ at the same total rate. Even the full set of label observations cannot tell a rate change from a change in the transition matrix element giving that rate.

**What would force equality?** An additive conserved energy alone allows arbitrary kinetics. Suppose a second conserved generator is $Q=\sum_i r_i E_i$ for sector energies, with coefficients fixed at a common velocity. A closed conversion transferring nonzero energy $u$ between two sectors with all other contributions unchanged requires $u(r_i-r_j)=0$. The rates then agree along any connected path of such conversions. The common value is still free. A pump, recoil or unmeasured reservoir can absorb the mismatch. Identifying the kinetic responses with the coefficients of a second conserved generator is an additional postulate. Even microscopic detailed balance permits multiplying both directions of a reaction by a channel-specific factor. Neither this argument nor LAW-0489 derives universal weak and optical rates.

## A specific mechanism that can fail

An attempt process has rate $a/\gamma$ and an ordinary competitor has rate $d/\gamma$. For each attempt independently sample whether another encounter from a fresh stream of rate $b/\gamma$ occurred in a preceding window $W\gamma^\eta$ in lab units. Assume stationary independent marks, instantaneous registration and no depletion. This yields a thinned Poisson process, including at high overlap. Reusing arrivals from a common stream correlates the marks and invalidates this lifetime formula. The stationary shutter selects a physical frame. With $x=bW$, the normalized pair rate and the ratio of its odds to rest odds are both

$$r(\gamma)=\frac{1-\exp(-x\gamma^{\eta-1})}{1-\exp(-x)}.$$

A local shutter ($\eta=1$) gives one, independent of the number of encounters. For a lab shutter ($\eta=0$), concavity of $1-e^{-x}$ bounds $r$ between $1/\gamma$ and 1. The leading correction is $r=\gamma^{-1}[1+x(1-\gamma^{-1})/2+O(x^2)]$. Only rare overlap gives a second full dilation. The zero-window result is a limit of ratios, with vanishing acceptance at fixed attempt rate. If both channels require the same gate their odds stay constant.

**Exploratory repair.** Give every attempt its own exponential memory window with mean $W\gamma^\eta$. Averaging the previous acceptance gives $r=(1+x)/(\gamma^{1-\eta}+x)$. Equivalently compare local arrival and erasure weights. With common scaling the clock-free rule uses just $bW/(1+bW)$, a dimensionless input. For a fixed lab erasure law the measured odds $O_\gamma=C/(x+\gamma)$ absorb any constant relative efficiency. At boosts $L<H$, $D=O_H/O_L$ determines $x=(HD-L)/(1-D)$ for $D\ne1$. Necessarily $L/H\le D<1$. At a midpoint $M$ this predicts, without fitting another coupling,

$$2/O_M=1/O_L+1/O_H.$$

This curvature test separates some finite shutters. At $x=1$ the fixed-window residual $(2/O_M-1/O_L-1/O_H)O_L$ is only −0.001278 at the proposed settings. The first study lacks that precision. A suitably varying detection efficiency or transition amplitude can still copy all three points.

## An independent spatial question

A local herald launches a return signal and arms a memory with exponential erasure rate $\lambda_i$. For a path $j$ let $T_j$ be its round-trip delay, $d_i$ a fixed electronics delay and $\epsilon_i$ path-independent readout efficiency. Count returns before erasure **per launch**, $P_{ij}=\epsilon_i\exp[-\lambda_i(T_j+d_i)]$. For three paths, each memory predicts the same fraction

$$F_i=\frac{\log(P_{i1}/P_{i2})}{\log(P_{i1}/P_{i3})}=\frac{T_2-T_1}{T_3-T_1}.$$

Use nonzero probabilities and unequal endpoint delays. This is a relative length fraction only with common known propagation and fixed endpoint response. The simulated delays 0.5, 1, 2 yield 1/3 for both memories. Adding 0.1 only to the second memory on the middle route gives 0.4. Path-dependent losses can copy this effect. Reverse routes, swap timers, vary launch spacing to expose pileup and calibrate attenuation on separate channels. Multiplying all delays by a common factor and dividing rates by it is invisible. A single location with a delay memory reproduces the records. This extends the earlier distance controls without replacing their identifiers. No spatial observation here selects emergence over an ordinary metric.
