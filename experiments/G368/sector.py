"""A driven, lossless two-mode electrical resonator on the material guide."""
from math import cos, pi, sin, sqrt

TITLE = "A returning charge excites two electrical normal modes"
MODEL = """A charge crossing a bond delivers a signed impulse to a lossless LC-line witness, localized at the departure node. A unit tick follows each impulse. Nodes j=1,…,w have grounded ends at 0 and w+1. Unit inductance, capacitance and node spacing fix angular frequencies ω_m=2sin(mπ/[2(w+1)]) and orthonormal shapes u_m(j)=sqrt(2/(w+1))sin(mπj/(w+1)). Retain m=1,2 only, initially at rest. A calibrated source kicks mode momentum by 0.7 k(y−x)u_m(x), with k the outgoing carrier occupation. The source supplies or absorbs the work of the kick. The line does not act back on the route or debit the reader’s token account. The terminal home and far pickups are projections of mode momentum at j=1,w, i.e. voltages in these normalized units. The home flux pickup projects mode displacement. A separate oscillator starts at zero phase, advances 0.22 rad per supplied tick and acquires 0.15 rad per unit of the post-tick home voltage. Its reading is cos(total phase). Mode energy sums (p²+ω²q²)/2. The forecast superposes retarded impulse responses. The evaluator alternates momentum kicks and exact free phase-space rotations and checks source work against final field energy. With no driven current both voltages and stored field energy vanish, while the oscillator retains its free phase. Moving charge is a classical imposed port drive. This two-mode line omits the other normal modes, radiation into free space and dynamical recoil. Grounded geometry, step duration, clock coupling and the dynamical field law are supplied."""
STUDIES = [
    ("Home voltage of the driven line", "voltage", "Does the local record fix the signed home voltage after the final unit tick?"),
    ("Home flux quadrature of the line", "flux", "Does the same record constrain the conjugate pickup as tightly as the voltage?"),
    ("Fringe of a voltage-sensitive clock", "cosine", "Does the retained record preserve the phase accumulated while the line rings?"),
    ("Energy left in two electrical modes", "energy", "Can a reader predict the retained field energy to 0.01 after source work?"),
    ("Voltage on the remote electrode", "voltage", "Can a reader at return predict an independently placed far-electrode pickup?"),
]


def readings(events, width, mode):
    modes = (1, 2)
    frequency = [2*sin(m*pi/(2*(width+1))) for m in modes]
    shapes = [[sqrt(2/(width+1))*sin(m*pi*j/(width+1)) for j in range(width+1)] for m in modes]
    kicks = [[0.7*e[4]*(e[1]-e[0])*shape[e[0]] for shape in shapes] for e in events]
    q = [0., 0.]
    p = [0., 0.]
    phase = 0.
    work = 0.
    for t, kick in enumerate(kicks):
        for j, omega in enumerate(frequency):
            if mode == 0:
                p[j] = sum(k[j]*cos(omega*(t-i+1)) for i,k in enumerate(kicks[:t+1]))
                q[j] = sum(k[j]*sin(omega*(t-i+1))/omega for i,k in enumerate(kicks[:t+1]))
            else:
                work += p[j]*kick[j] + kick[j]**2/2
                post = p[j]+kick[j]
                q[j],p[j] = (q[j]*cos(omega) + post*sin(omega)/omega,
                             post*cos(omega) - omega*q[j]*sin(omega))
        phase += .22 + .15*sum(shapes[j][1]*p[j] for j in range(2))
    energy = sum((p[j]**2+(frequency[j]*q[j])**2)/2 for j in range(2))
    if mode:
        assert abs(energy-work) < 1e-9*(1+energy)
    return (sum(shapes[j][1]*p[j] for j in range(2)),
            sum(shapes[j][1]*q[j] for j in range(2)), cos(phase), energy,
            sum(shapes[j][width]*p[j] for j in range(2)))
