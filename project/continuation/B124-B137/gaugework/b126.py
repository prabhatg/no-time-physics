from author import *
root=BASE
common="""## Frozen dynamics and reader

Four sites form a periodic ring with two spinless staggered fermions, background occupations 1010 and four three-valued Z₃ electric links. Solve the local Gauss constraint fᵢ−fᵢ₋₁=nᵢ−bᵢ (mod 3). A forward hop lowers fᵢ by one and moves the particle one site. The Hamiltonian has electric term gΣ[1−cos(2πfᵢ/3)], alternating mass mΣ(−1)ⁱnᵢ and directed hopping −J e^{iφ} plus its Hermitian conjugate, with the phase placed at the seam. Hopping also carries the fermionic sign. All initial states have matter 1010; the global flux is either sharp zero or a prescribed equal-amplitude phase state Σ_f exp(2πikf/3)|ffff⟩/√3 with k=0 or 1. The complete ordered pulses, including closed and cut seams, are frozen in [study.py](study.py).

A resonant isolated two-site matter hop gives P=sin²(Jτ) and fixes the reference hopping on the first positive branch. The numerical inputs use J=.77 in that reference and known multiplicative changes on other pulses. Electric scale, staggering, twist, durations, units and gate shapes are independently supplied. Time enters as exposure in e^(−iHτ), with ℏ=1 and radians per action unit. No physical meter, continuum speed or gravitational coupling is inferred.

Predictions work in the 18-dimensional subspace solved by Gauss's law. The hidden evaluator builds all 1296 unconstrained matter/link basis states independently with creation and shift operators, propagates by sparse exponential action, and projects back for reading. Charge leakage, unitarity, Hermitian spectral propagation, doubling the final step and periodicity under a 2π shift of every seam phase are controls (tolerance 1e−9). Exact cohort expectations are evaluated on predeclared preparations. A funded single terminal read with probability 0.89 is independent of the system; 0.11 losses contribute zero signed signal per issued preparation. The reader has prescribed preparations, pulses and known terminal analyzer settings, with internal quantum amplitudes hidden. All drives finish. Require absolute error at most 0.01 in all named cases. This is a discrete Z₃ gauge-matter analogue; its dynamical charges and winding sectors address a mechanism missing from B121, while its gauge group differs from SU(3)."""
data=[
 ('T340','boundary','Fermionic winding after the seam is closed','probability',
 'Can a bond oscillation calibrated on an open guide predict recovery of the initial matter pattern when fermions acquire a possible closed circuit?',
 'Compare the Fermi model with sign-free hard-core particles. They have identical nearest-neighbor open-chain matrix elements and bond calibration. On the two-particle closed ring a hop across the seam contributes a minus sign for fermions. Read the probability of 1010 irrespective of flux.',
 'The seam phase has no effect on a cut bond. A sharp or coherent global flux on a closed ring can expose the exchange sign.',
 'Transfer of one bond calibration to a closed two-particle gauge clock.'),
 ('G403','string','Field strings after a hopping quench','occupied-links',
 'Does local matter calibration predict electric string occupation when the field carries energy?',
 'Compare full electric backreaction against zero string tension at fixed gauge transport. Both obey Gauss law and agree at g=0; both pass the local resonant calibration. Measure the expected number of links with f≠0 after switching.',
 'A positive electric cost changes matter hopping and final string populations. The slope at zero coupling alone does not fix held finite-coupling reads.',
 'Transfer to a dynamical field observable; a supplied string tension remains essential.'),
 ('T341','coherence','Interfering global flux preparations on the gauge ring','probability',
 'Can a projection onto the initial gauge-matter state distinguish an unobserved electric-flux measurement from uninterrupted evolution?',
 'The reference preserves flux coherence. The competitor projectively measures the seam electric flux after the first interval, discards its outcome, and resumes. Both fit a stationary sharp-flux control. At the endpoint project onto the initial coherent gauge-matter preparation.',
 'Unobserved flux interrogation can destroy a return interference without changing Gauss law or total particle number.',
 'Backreaction on a gauge-invariant state-return clock.'),
 ('G404','meter','Matter-pattern recovery after an unread flux measurement','probability',
 'Does the same unread electric meter change an instrument which sees matter only?',
 'On the evaluator and candidate an unread three-outcome seam-flux projection occurs after pulse one. The competitor treats it as transparent. Both fit an initial stationary sharp state. Read only the total probability of the original matter pattern, summing over every flux.',
 'If later local hopping recombines paths, ignoring the meter can spoil a matter-only return; isolated branches or cut cycles can be insensitive.',
 'Held-out matter read after a field measurement, without access to the meter outcome.'),
 ('T342','order','Ramsey sensitivity to a time-dependent gauge seam','quadrature',
 'Does an auxiliary Ramsey clock see the order of the externally imposed twist after a mean-phase calibration?',
 'Compare ordered switching with replacement of each seam phase by its duration-weighted average. Both fit a constant twist and an open seam. Prepare one reference arm stationary in the initial state and propagate the other. The terminal y expectation is Im⟨ψ₀|U|ψ₀⟩ for the specified reference-arm sign.',
 'A signed arm read can distinguish twist switching and its mean even if the seam is periodic in each step. The reference arm and switching phase convention are inputs.',
 'Order-sensitive transfer into an independently specified reference arm.')]
specs=[dict(id=i,key=k,title=t,unit=u,question=q,protocol=p,hypothesis=h,interpretation=lev,level=lev,scope='The field has three electric states per link. This finite ring does not yield a QCD spectrum or a physical duration unit.') for i,k,t,u,q,p,h,lev in data]
specs[1]['protocol'] += "\n\n## Registered correction test for B121\n\nThe B121 p+q≤4 window failed its 0.01 clock and work targets (the largest errors were 0.139866 and 0.233384). Its work reference at cutoff six shifted by 0.003433 upon increasing the cutoff to seven, beyond the 0.001 stability target. Keep all old outcomes. An independent secondary SU(3) study tests the specific omitted-channel explanation on three new pulse trains. Expand the forecast to p+q≤6 and keep the old cutoff-four forecast for every case; the evaluator expands to ten and repeats at eleven. Take all inputs including the electric calibration and Ramsey arm sign from T328. Freeze the three new oriented pulses in su3_revision.py, report errors for both terminal clock y and port work, and retain the 0.01 absolute and 0.001 reference-stability targets separately. This changes only the SU(3) window; the primary ring experiment uses a different group. All six expectations are simulated."
if __name__=='__main__':
    if sys.argv[1]=='freeze':
        for s in specs: freeze(root,s,'suite126.py',['ring.py','suiteio.py'],common)
    else:
        studies=[score(root/s['id'],s) for s in specs]
        ms=[json.loads((root/s['id']/'metrics.json').read_text()) for s in specs]
        (root/'B126.json').write_text(json.dumps(dict(title='Dynamical matter and winding in a finite gauge ring',
         finding=f"Sign-free winding reached {ms[0]['worst_competitor']:.5g} matter-return error. An unread field meter changed the initial-state projection by up to {ms[2]['worst_competitor']:.5g} and matter return by up to {ms[3]['worst_competitor']:.5g}.",
         interpretation='Each hop transports both charge and link flux. A single bond calibration and gauge invariance leave distinct predictions after closing or measuring the ring.',
         supplied='Periodic four-site Z₃ lattice, staggered background, fermion statistics, electric and hopping energies, global flux preparation, switching durations, projective meter and ℏ=1.',
         next='Test whether momentum averaging of a flavor clock can be distinguished from genuine measurement-induced dephasing once mean calibration spectra match.',studies=studies),indent=2)+'\n')
