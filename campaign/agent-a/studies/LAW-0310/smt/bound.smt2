; benchmark generated from python API
(set-info :status unknown)
(declare-fun v () Real)
(declare-fun q () Real)
(assert
 (>= v 0.0))
(assert
 (and (distinct q 1.0) true))
(assert
 (>= (- 1.0 (/ (- (* 9.0 (+ (* q q) v)) 1.0) 8.0)) (/ (* 9.0 (- 1.0 q)) 4.0)))
(check-sat)
