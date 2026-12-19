; benchmark generated from python API
(set-info :status unknown)
(declare-fun u () Real)
(declare-fun v () Real)
(assert
 (= (/ 1.0 2.0) u))
(assert
 (= (/ 1.0 4.0) v))
(assert
 (and (distinct (* u (- 1.0 u)) (* v (- 1.0 v))) true))
(check-sat)
