"""Autonomous relative-coordinate two-body scattering and finite-lead matching."""
import numpy as np

JC, JS = 1.0, 0.3
J = JC + JS
GAPS = np.array([0.0, 0.2, 0.65, 0.85])  # 00, 10, 01, 11
EC, ES = 0.16, 0.28
INCIDENT = np.array([1.0, 0.0])


def channels(k):
    energy = 2 * J * (1 - np.cos(k))
    wave = np.arccos(1 - (energy - np.array([0.0, ES - EC])) / (2 * J))
    return energy, wave, np.sqrt(np.sin(wave) / np.sin(k))


def interaction(q, eta, g):
    return np.array([[0.35 + eta*q, g], [g, -0.15 + eta*q]])


def contact(k, q, eta, g):
    _, wave, flux = channels(k)
    admittance = np.diag(2j * J * np.sin(wave))
    inverse_problem = admittance - interaction(q, eta, g)
    transmission = np.linalg.solve(inverse_problem, admittance @ INCIDENT)
    derivative = np.linalg.solve(inverse_problem, eta * transmission)
    return flux * (transmission - INCIDENT), flux * transmission, flux * derivative


def matched(k, q, eta, g):
    """Seven-site real-space difference equations with exact outgoing boundaries."""
    energy, wave, flux = channels(k)
    n = 7
    kinetic = np.diag(np.full(n, 2*J)) + np.diag(np.full(n-1, -J), 1) + np.diag(np.full(n-1, -J), -1)
    h = np.kron(kinetic, np.eye(2)) + np.kron(np.eye(n), np.diag([0, ES-EC]))
    h[6:8, 6:8] += interaction(q, eta, g)
    lhs = np.eye(2*n, dtype=complex)*energy - h
    outgoing = np.diag(J*np.exp(1j*wave))
    lhs[:2, :2] += outgoing
    lhs[-2:, -2:] += outgoing
    rhs = np.zeros(2*n, dtype=complex)
    rhs[0] = 2j*J*np.sin(k)*np.exp(-3j*k)
    psi = np.linalg.solve(lhs, rhs)
    reflected = (psi[:2]-INCIDENT*np.exp(-3j*k))*np.exp(-3j*wave)
    transmitted = psi[-2:]*np.exp(-3j*wave)
    return reflected*flux, transmitted*flux


def reference(k, eta, g):
    r, _, derivative = contact(k, 0.0, eta, g)
    return -np.vdot(r, derivative).imag / np.vdot(r, r).real


def fringes(reflected):
    yield_by_state = np.sum(abs(reflected)**2, axis=1)
    # Kets per internal channel, in the order 00, 10, 01, 11.
    density = reflected @ reflected.conj().T / 4
    prob = np.trace(density).real
    a = 2*(density[1,0]+density[3,2])/prob
    b = 2*(density[2,0]+density[3,1])/prob
    pair = 2*density[2,1]/(density[2,2]+density[1,1])
    return yield_by_state, density, np.array([a,b,pair])


def measure(case):
    k,eta,g = (case[key] for key in ('k','eta','g'))
    rts = [contact(k,q,eta,g) for q in GAPS]
    r,t = (np.stack([a[i] for a in rts]) for i in (0,1))
    rm,tm = (np.stack(seq) for seq in zip(*(matched(k,q,eta,g) for q in GAPS)))
    independent_error = max(np.max(abs(r-rm)), np.max(abs(t-tm)))
    yields, density, fringe = fringes(rm)
    _, _, forecast_fringes = fringes(r)
    raw = dict(case)
    return_prob = np.trace(density).real
    rprob, tprob = (np.mean(abs(z)**2, axis=0) for z in (rm,tm))
    raw.update(return_yield=return_prob,miss_yield=sum(tprob),return_elastic=rprob[0],
               return_converted=rprob[1],miss_elastic=tprob[0],miss_converted=tprob[1],
               converted_yield=rprob[1]+tprob[1],amplitude_check=independent_error,
               flux_error=max(abs(1-np.sum(abs(rm)**2+abs(tm)**2,axis=1))),
               model_fringe_check=np.max(abs(fringe-forecast_fringes)))
    for name, value in zip(('00','10','01','11'), yields):
        raw['R_'+name] = value
        raw['pop_'+name+'_given_return'] = value/(4*return_prob)
    raw.update(yield_span=np.ptp(yields),excited_B_given_return=(yields[2]+yields[3])/(4*return_prob))
    tau = reference(k,eta,g)
    raw['tau_ref'] = tau
    test_step = 1e-5
    rp = matched(k, test_step, eta, g)[0]
    rn = matched(k, -test_step, eta, g)[0]
    finite_tau = -np.vdot(rm[0],(rp-rn)/(2*test_step)).imag / yields[0]
    raw['reference_check'] = abs(tau-finite_tau)
    for z, gap, name in zip(fringe, (.2,.65,.45), ('A','B','pair')):
        predicted = np.exp(-1j*gap*tau)
        fixed = np.exp(-1j*gap*reference(np.pi/2,eta,g))
        raw.update({key+'_'+name: val for key,val in [
            ('real',z.real), ('imag',z.imag),('visibility',abs(z)),('phase',np.angle(z)),
            ('target_real',predicted.real),('target_imag',predicted.imag),
            ('error',abs(z-predicted)), ('fixed_cal_error',abs(z-fixed))]})
    raw['pass_all_bound'] = int(max(raw['error_'+kind] for kind in ('A','B','pair')) < 0.01)
    return raw, rm, tm


def energy(raw, rm, tm):
    k = raw['k']
    _,wave,_ = channels(k)
    probabilities = np.mean(abs(rm)**2+abs(tm)**2,axis=0)
    kinetic_per_hop = 2 * (np.cos(k)-np.cos(wave))
    converted = probabilities[1]
    carrier = JC * (probabilities @ kinetic_per_hop)
    support = JS * (probabilities @ kinetic_per_hop)
    controller, store = -EC*converted, ES*converted
    right = support+controller+store
    left = carrier
    grav = .008
    def delta_potential(x):
        return -grav*(left/abs(x+1)+right/abs(x-1))
    h=1e-4
    field = grav*(right-left)
    derivative = -(delta_potential(h)-delta_potential(-h))/(2*h)
    signed_out = np.mean(abs(tm)**2-abs(rm)**2,axis=0)
    delta_pc = signed_out @ wave-k
    # Compute the support momentum from the opposite momentum in each outgoing mode.
    delta_ps = signed_out @ (-wave)+k
    raw.update(carrier_kinetic=carrier,support_kinetic=support,controller_energy=controller,
               stored_energy=store,total_energy_delta=left+right,carrier_quasimomentum=delta_pc,
               support_quasimomentum=delta_ps,total_quasimomentum_delta=delta_pc+delta_ps,
               calorimeter_left=left,calorimeter_right=right,field_x=field,
               field_x_finite_difference=derivative,field_check=abs(field-derivative),
               analytic_carrier_check=abs(carrier+(ES-EC)*JC/J*converted))
    return raw


def ranging(length):
    k0,k1 = .90,1.08
    theta=.37
    contacts = [contact(k,0,.4,.7)[0][0] for k in (k0,k1)]
    checks = [matched(k,0,.4,.7)[0][0] for k in (k0,k1)]
    calibration = np.array(contacts)/np.abs(contacts)
    local = np.array(checks)/np.abs(checks)
    ks = np.array([k0,k1])
    readings = local*np.exp(1j*(2*ks*length+theta))
    corrected = readings*calibration.conj()
    inferred = np.angle(corrected[1]*corrected[0].conj())/(2*(k1-k0))
    blind = np.angle(readings[1]*readings[0].conj())/(2*(k1-k0))
    shifted = local*np.exp(1j*(2*ks*(length+1)+theta-2*k0))
    linear = local*np.exp(1j*(2*ks*(length+1)+theta-2*ks))
    return dict(length=length,k_low=k0,k_high=k1,phase_offset=theta,low_phase=np.angle(readings[0]),
                high_phase=np.angle(readings[1]),inferred=inferred,absolute_error=abs(inferred-length),
                blind_range=blind,blind_signed_error=blind-length,
                one_k_ambiguity=abs(readings[0]-shifted[0]),second_k_separation=abs(readings[1]-shifted[1]),
                linear_phase_ambiguity=np.max(abs(readings-linear)),
                calibration_check=np.max(abs(np.array(contacts)-np.array(checks))))
