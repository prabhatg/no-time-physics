; Let u=sqrt(1-k), b the mirror lapse, and R the outer source radius.
; C=3*N_wall*(pB-pA)/(2*rho) may have either sign.
; z is the frequency-shift difference, and d the difference of g*Nmid/b.
; The constraints below are the closed TOV lapse and gradient identities,
; after multiplying out nonzero denominators. They do not prove TOV itself.
(set-logic QF_NRA)
(declare-const u Real)
(declare-const b Real)
(declare-const R Real)
(declare-const C Real)
(declare-const z Real)
(declare-const d Real)
(assert (> u 0))
(assert (<= u 1))
(assert (> R 0))
(assert (> b 0))
(assert (= (* u b z) (* C (- u 1))))
(assert (= (* 2 R u b d) (* C (- (* u u) 1))))
(assert (not (= (* (+ 1 u) z) (* 2 R d))))
(check-sat)
