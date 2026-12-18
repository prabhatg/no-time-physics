; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun v () Real)
(assert
 (> p 0.0))
(assert
 (= (* (+ 1.0 p) v) 1.0))
(assert
 (or (>= v 1.0) (<= v 0.0)))
(check-sat)
