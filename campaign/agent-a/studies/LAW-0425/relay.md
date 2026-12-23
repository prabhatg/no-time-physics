# What the rule supplies and what a rival has to pay

## A trial with no new-link calibration

The [decision](gate.md) specified the rule and both inputs before formal verification. Use a finite directed acyclic history with two marked maximal events A and B, called tips. A root is an earlier minimal event at the start of one or two chains. Each chain is made of covers, meaning that no intermediate event lies between successive ends. Interiors are disjoint. A tip has at most one chain from any given root. The two tips and the allowed history class are inputs. A history with hidden intermediate events is outside the class.

Release two independent requests. Each tip selects one of its chains uniformly, then forwards a fresh token through a copy of that chain towards the root's register. Old events do not receive messages from their future. Every receive, store and merge is a **new** event, with dependencies along the newly traversed route. A pair of tokens that reach the same register creates one joint child. By transitivity both original tips then precede that child. The effective connection is a new shared descendant. For chains longer than one, the child need not cover either tip. This does not create a direct spacelike edge between the tips or extend influence beyond the available routes.

Let the root sets be U and V with sizes m and n, both positive. For common root r let the two chain depths be $a_r,b_r$. Token wavefronts start together. Each copied cover costs a single slot. Storage is perfect, and a merge adds no slot. The full successful part of the joint probability generating function is

$$
G(x,y)=\frac{1}{mn}\sum_{r\in U\cap V} x^{\max(a_r,b_r)} y^{a_r+b_r}.
$$

The missing mass is the probability of silence through the known longest arm. Thus the effective connection strength is $G(1,1)=|U\cap V|/(mn)$. This is a probability per release. It is neither a field coupling nor an energy. The x exponent gives time to a joint record at the register, and the y exponent counts the length of the route actually used. A return notification to a distant observer takes additional time. If no common root exists the rule forbids a joint child. The support alone cannot tell which joint child will actually occur in a stochastic run.

|Frozen case|Common depth pairs|G|Conditional mean slot|Conditional mean path|
|---|---|---|---:|---:|
|I|(1,2), (2,2)|$(x^2 y^3+x^2y^4)/9$|2|7/2|
|II|(1,2), (1,3)|$(x^2 y^3+x^3y^4)/9$|5/2|7/2|

In both cases each tip also has one private depth-one root. Seven of nine equally weighted draws fail. The two cases have the same entire path-length distribution and the same first possible arrival. Yet mean successful delay changes by 25%. A model inferring the whole timing law from route length alone fails even in this small system. Conditioning on success is used only for those two displayed means. [All nine outcomes in Lean](Work.lean) and [a discrete scheduler](proof.py) include the seven failures.

## Explicit board on a fundamental metric

Take basis vectors $e_1=(1,0)$ and $e_2=(1/2,\sqrt{3}/2)$ in a static laboratory plane, in units of one line length. A pair of integers denotes coefficients in this basis. A and B are at (0,0) and (2,0). Use two routes between them.

|Route|Successive board coordinates in the triangular basis|Register position|
|---|---|---|
|Upper|(0,0), (0,1), (1,1), (2,0)|After segment 1 from A|
|Lower|(0,0), (0,−1), (1,−1), (2,−1), (2,0)|After segment 2 in case I, segment 1 in case II|

The two private lines go outwards to (−1,0) and (3,0). Every step has squared length $\Delta i^2+\Delta i\Delta j+\Delta j^2=1$. A and B are two Euclidean units apart even though their shortest available shared route uses three edges. Each example has nine unit sections, two independent three-way selectors, two shared registers and two private endpoints. The same chains can carry earlier records in one direction and fresh ones in the reverse direction after reset. Relay sites and endpoint memory are available in both accounts. Equal delays, isolated lines, bend behavior, local reading, launch and synchronization are common idealizations. A cut, finite thickness, signal speed, switching overhead and synchronization are engineering resources. The coordinates are one constructive realization, not seven lengths fitted to the new records. Neither the spatial dimension nor a physical unit is derived.

The metric model uses the prepared history to locate the same registers. Selecting the same two indices makes equal root tests agree. Induction gives the arrival slot of a token on a chain of depth a as a. The stored earlier token waits for the later one, so the same maximum and sum appear. Even the failures agree draw by draw. Each selector, each line, each endpoint and each register has a matching role. No central oracle for the next edge is needed.

[Lean](Work.lean) proves the slot recursion, equality for arbitrary individual arms and equality of any weighted finite readout applied to the record. The board may also log the chosen arms and each hop. The coupling then agrees at every internal step. Matched physical errors can be included by sharing the same subsequent noise kernel. The embedding, hardware interpretation and extension to physical noise are analytic assumptions. This proof concerns this rule and its bounded implementations. It is not a theorem that arbitrary dynamical spacetime can be embedded with equal resources.

## Why the history itself does not imply the probability

Give both tips probability p on the first shared root and $(1-p)/2$ on each of their remaining arms, keeping the same covers and independently drawing. This intervention supplies the arm ordering. The joint probability becomes $p^2+(1-p)^2/4$. At $p=1/2$ it is 5/16. Even measuring 2/9 does not establish unbiased choice. At $p=1/15$ the total is again 2/9, but the probability of using the first root conditional on success is 1/50 instead of 1/2. This changes the delay histogram in case II. With a symmetric selector, correlations between the tips can also change success. Independent draws are substantial input. A changed register holding time would change the time law with the same stored order.

Uniform selection is natural under a **local** restriction that the first selector sees interchangeable ports and no history-specific weights. Global order symmetries need not exchange different-depth arms. Equivariance alone does not force this restriction. Nor does an acyclic set of dependencies supply equal physical traversal periods or a common release time. It gives a protocol conditional on the supplied routing dynamics.

## Gate result

The metric implementation inherits the same generative rule. Charging it a fitted Bernoulli rate, a delay per arm or another graph choice would charge it for resources already known on both sides. There are zero additional fitted response parameters. With equal nuisance measures the two record likelihoods coincide on every history of positive probability. At adaptive rounds, condition on the common record so far, apply the same intervention rule and repeat the coupling. The product probabilities agree, including stopping and silence. Integrating a common nuisance prior preserves equality. A mixture weight between origins has zero derivative and Fisher rank zero. Bayes factor one does not impose equal posterior odds unless prior odds are equal. Every test of these matched origins has power equal to size, including a test at 5% size, at any finite sample count.

The conditional timing prediction is informative about routing. The existence of the board disproves the claim that a fundamental metric must fit it separately. If a theory demands that **all** causal reachability be identified with the physical light-cone order, the isolated lines would be an incomplete description. Such a claim needs separate localization, capacity and access assumptions. The present record comparison never assumes that every timelike path emits a token.
