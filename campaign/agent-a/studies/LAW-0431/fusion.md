# Generating space from local incidence

## How to choose a partner

Choose root arity m by the [device rule](selection.md). Create m anonymous children. Thereafter read only the immediately preceding parent lists. Siblings share an immediate parent.

1. Each sibling pair x,y with common parent g nominates a group. Start with x,y. Include every other z that is a sibling of both but is **not** a child of g.
2. Create one common child per distinct group. A current event with only one parent also creates one private child. This boundary rule matters.
3. Keep the incidence records. Put an independently chosen fresh bit from each participant in its own incoming cell. Multiple proposals for the same group are one transaction. All children may continue.

No positions, numerical depth, ordered ports, m after initialization, inherited color labels or distant search enter this version. The nomination looks at the parents and their children. Below we prove every group is a clique, all its pair nominations agree and each sibling edge belongs to just one group. Endpoints can locally deduplicate nominations by member list. A joint rewrite creates one event. The [implementation](blind.py) uses opaque handles for tie-breaking. Permuting handles changes no incidence. The program retains earlier layers and a dictionary of nominations for auditing.

**Physical price.** Siblings must be able to interact through a cell retained by their shared parent. A parent cannot receive a signal into its own past. An implementation needs an active relay or a primitive joint transition at a later event. A closed list of each parent's children and a readiness rule are required. Synchronous layers supply readiness in the simulation. A relativistic asynchronous implementation has not been derived. Completely disconnected components never meet. This is the locality budget of [0426](../LAW-0426/cut.md).

## Proof by reconstruction after growth

For proof only, assign the first m children the m unit vectors $e_i$ in an arbitrary order. Inductively the layer at depth n consists of all nonnegative integer vectors of sum n, one each, with parent links deleting one positive unit. Depth is the chain count back to the root.

* A sibling pair has $x=g+e_i,\ y=g+e_j$ for unique g and distinct i,j. Its unique possible next vector is $u=g+e_i+e_j$.
* A third sibling z of both can be written $z=x-e_a+e_b$, $a\ne b$. Since $z-y=e_i+e_b-e_j-e_a$ is one transfer, cancellation requires $a=i$ (then z is another child of g) or $b=j$ (then $z=u-e_a$). Excluding x and y, the latter case with $a\ne i$ cannot be a child of g. Conversely every other parent of u passes the test. Thus the group is exactly the parent set of u.
* Every u with at least two positive entries has a sibling pair as parents. Its parent set determines u by componentwise maximum. If u has only one positive entry it is exactly the private successor of a one-parent event. This gives all and only the desired vectors once. Each event therefore has m outgoing links. Its indegree is its number of positive entries, at most m. The number of siblings is at most $m(m-1)$.

The coordinates are a consequence of the rewrite. The rule nonetheless enforces all commutation squares of a free commutative monoid. A flat affine structure is encoded in the pattern of permitted births. It does not follow that arbitrary local mergers develop that structure.

[Z3](solver431.py) checks both directions of the triangle and uniqueness of the upper vector with unbounded nonnegative components for m = 2 through 6, taking i,j first by symmetry. [Blind runs](blind.log) for each arity used two independent shuffles. For m = 4, 70,196 links after initialization through depth 24 passed per run, with all 2,925 final positions distinct. The [original implementation](assembly.py) passes labeled sibling authorizations to color requests. At m = 4 and depth 36 it checked 329,004 independently generated input bits, 91,390 events and 9,139 final events. The uncolored version followed [Agent B #914](https://github.com/prabhatg/no-time-physics/pull/914) challenging the [opening version](gate.md).

### Eight tips and the price of a correct guess

Enroll eight tips at depth 16 in an already generated graph. Take first coordinates $(j,16-j)$ and the others zero for $j=1,2,5,6,9,10,13,14$. This enrollment uses the audit chart **after** growth. The tips induce four isolated sibling edges on that boundary. Shuffle their handles. A blind guess of the four pairs succeeds on 384 of 40,320 permutations, or 1/105. The uncolored rule gives all four pairs exactly from past incidence. Enrollment guarantees the structure. This is a construction, not empirical performance on unknown graphs.

Under the restricted [0425](../LAW-0425/growth.md) observation removing the distinguishing incidence, the 1/105 limit still holds. The full incidence supplies $\log_2(105)=6.714$ bits about a uniformly shuffled matching. The rule permits only joint events with a local witness. It cannot recover an independent secret pairing.

## Dimension tests

Neighbors in a layer share a parent, equivalently a child. Their vectors differ by $e_i-e_j$. The graph distance is half the count-vector L¹ difference. Each move removes at most one unit of excess, and transfers from excess to deficit attain the bound. This is a spatial diagnostic. A signal must still move forward.

With center components at least R, the radius-R ball is the full root-lattice ball of $A_{m-1}$. Use a margin 2R for doubling. For shell j choose positive and negative supports of sizes a,b, then compose j on each. The count is

$$
S_m(j)=\sum_{a,b\ge1,\ a+b\le m}
{m\choose a}{m-a\choose b}{j-1\choose a-1}{j-1\choose b-1}.
$$

This has degree $m-2$ with positive leading coefficient. The ball has dimension $m-1$. At m = 4 this is the face-centered cubic lattice, $S_4(j)=10j^2+2$ and $B_4(R)=(10R^3+15R^2+11R+3)/3$. The hop norm is polyhedral. Euclidean propagation needs a separate test.

|R|Three ports|Four ports|Five ports|
|---:|---:|---:|---:|
|16|1.955620|2.932546|3.908249|
|64|1.988773|2.983101|3.977348|
|256|1.997185|2.995774|3.994357|
|1024|1.999296|2.998943|3.998591|

The figures are $\log_2[B(2R)/B(R)]$. [Exact counts](assembly.log) have no sampling error, with rounding below 0.000001. The four-port radius-1024 ball contains 3,584,386,049 events. Large counts are formula evaluations. Breadth-first enumeration checks all radii through ten.

The number born at depth n is $\binom{n+m-1}{m-1}$ and through n is $\binom{n+m}{m}$. The causal order is componentwise. For nonnegative endpoint displacement k the interval contains $\prod_i(1+k_i)$ events. From the origin to $(r,r,r,r)$ there are $(r+1)^4$ events in depth 4r. Yet the limiting probability of comparability for two uniform interval points is $2/2^4=1/8$ versus $1/10$ in a flat 3+1 Lorentz diamond. For the latter, normalize the diamond height to one. The probability is twice the mean of $[(1-t)^2-r^2]^2$ with radial weight $r^2$ over $0<r<\min(t,1-t)$. The generated cone has four extreme rays. A round light cone has infinitely many.

## Which part comes from capacity?

Retain all m continuations and identify words only by a fixed set of allowed adjacent swaps. If one pair cannot swap, projecting to that pair leaves its binary subword invariant. There are at least $2^n$ depth-n events. With just one pair missing at m = 4 the exact count is $\sum_{j=0}^n 2^j(n-j+1)=2^{n+2}-n-3$. At n = 64 the ideal count is 47,905 versus more than $7\times10^{19}$. Under **any subexponential total budget**, with positive minimum resource per event and all continuations retained, complete exchange is necessary within this family. The budget must still accommodate the polynomial solution. Finite memory per event alone does not force it.

Retrying delayed local authorizations with fixed positive success probability independently completes each finite dependency graph almost surely, at an unpriced timing cost. A permanently missing exchange type is different. There is no demonstrated attraction from generic defective graphs. A fixed total memory eventually saturates even the fused law. A complete archive with fresh independent bits requires storage proportional to their number, distributed here over past nodes. Each child reads its immediate parent bits. It cannot compress all ancestral innovations losslessly into those cells.
