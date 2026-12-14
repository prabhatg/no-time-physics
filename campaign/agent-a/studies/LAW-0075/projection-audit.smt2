(set-logic QF_LRA)
(declare-const full Real)
(declare-const measured Real)
(declare-const variance Real)

; The measured bare Hamiltonian need not be a positive summand of the full invariant.
(push)
(assert (= full (+ (/ 1 2) (/ 1 4))))
(assert (= measured 1))
(assert (<= measured full))
(check-sat)
(pop)

; The example stationary auxiliary Gaussian exceeds the ground-mode variance.
(push)
(assert (= variance (+ (/ 1 2) (/ 1 8))))
(assert (= variance (/ 1 2)))
(check-sat)
(pop)
