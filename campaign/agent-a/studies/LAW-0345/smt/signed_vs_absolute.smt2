; benchmark generated from python API
(set-info :status unknown)
(declare-fun u () Real)
(declare-fun v () Real)
(assert
 (>= u 0.0))
(assert
 (> v 0.0))
(assert
 (= (- u v) (+ u v)))
(check-sat)
