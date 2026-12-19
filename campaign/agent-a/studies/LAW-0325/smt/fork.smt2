; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun v () Real)
(declare-fun u () Real)
(assert
 (= (+ x y) 1.0))
(assert
 (= x 1.0))
(assert
 (= (+ u v) 1.0))
(assert
 (= u 0.0))
(assert
 (and (distinct y v) true))
(check-sat)
