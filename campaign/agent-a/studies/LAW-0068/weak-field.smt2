(set-logic QF_NRA)
(declare-const k Real)
(declare-const gamma Real)
(declare-const phase Real)
(declare-const hazard Real)
(declare-const spatialBias Real)

; A shared nonzero source and a noiseless, stable angle determine gamma.
(push)
(assert (not (= k 0)))
(assert (= (* (+ 1 gamma) k) (* 2 k)))
(assert (not (= gamma 1)))
(check-sat)
(pop)

; Either sign of lapse-only deflection fails the relative 3% angular band.
(push)
(assert (not (= k 0)))
(assert (<= (* (- k (* 2 k)) (- k (* 2 k)))
            (* (/ 9 10000) (* 2 k) (* 2 k))))
(check-sat)
(pop)

; A rival with half the primary physical signal cannot match a stable witness.
(push)
(assert (not (= k 0)))
(assert (= spatialBias 0))
(assert (= (+ k spatialBias) (* 2 k)))
(check-sat)
(pop)

; Co-response can match both exact clock digitizations, main angle, and witness.
(push)
(assert (= phase (- 3)))
(assert (= hazard (- 5)))
(assert (= k 7))
(assert (= (+ phase phase) (* 2 phase)))
(assert (= (+ hazard hazard) (* 2 hazard)))
(assert (= (+ k k) (* 2 k)))
(assert (= (+ k spatialBias) (* 2 k)))
(check-sat)
(pop)
