; benchmark generated from python API
(set-info :status unknown)
(declare-fun v () Real)
(declare-fun u () Real)
(assert
 (= (+ u v) 1.0))
(assert
 (= (+ u (* 2.0 v)) 1.0))
(assert
 (and (distinct v 0.0) true))
(check-sat)
