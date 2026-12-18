; benchmark generated from python API
(set-info :status unknown)
(declare-fun v () Real)
(declare-fun R () Real)
(assert
 (>= v 0.0))
(assert
 (< v 3.0))
(assert
 (= (* (- 3.0 v) R) 3.0))
(assert
 (< R 1.0))
(check-sat)
