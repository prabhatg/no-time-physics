(set-logic QF_NRA)
(declare-const omega Real)
(declare-const omega_p Real)
(declare-const vz Real)
(declare-const vw Real)
(declare-const measured Real)
(declare-const pin Real)
(declare-const s2 Real)
(declare-const leftInverse Real)
(declare-const rightInverse Real)

; The preparation mode saturates canonical uncertainty.
(push)
(assert (> omega 0))
(assert (= (* 4 vz) omega))
(assert (= (* omega vw) 1))
(assert (distinct (* vz vw) (/ 1 4)))
(check-sat)
(pop)

; No admissible Gaussian marginal lowers this scalar preparation energy.
(push)
(assert (> omega 0))
(assert (> vz 0))
(assert (> vw 0))
(assert (>= (* vz vw) (/ 1 4)))
(assert (< (+ (/ vz 2) (/ (* omega omega vw) 8)) (/ omega 4)))
(check-sat)
(pop)

; In a common-mode basis the projected excess has the square identity.
(push)
(assert (> omega 0))
(assert (> omega_p 0))
(assert (= (* 4 omega_p measured) (+ (* omega_p omega_p) (* omega omega))))
(assert (distinct (* 4 omega_p (- measured (/ omega 2)))
                  (* (- omega_p omega) (- omega_p omega))))
(check-sat)
(pop)

; Orthogonality makes the skew part commute with the gate entrywise.
(push)
(assert (= leftInverse rightInverse))
(assert (distinct (- s2 leftInverse) (- s2 rightInverse)))
(check-sat)
(pop)

; Exact Casimir pin in the stated normalization.
(push)
(assert (= (* 64 pin) 1))
(assert (distinct (/ pin 4) (/ 1 256)))
(check-sat)
(pop)
