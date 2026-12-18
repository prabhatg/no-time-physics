; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun v () Real)
(assert
 (= p 2.0))
(assert
 (>= (+ (* 16.0 (- v p)) p) 0.0))
(assert
 (= v (/ 61.0 32.0)))
(check-sat)
