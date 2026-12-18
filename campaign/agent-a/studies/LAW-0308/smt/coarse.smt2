; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun v () Real)
(declare-fun u () Real)
(assert
 (= x y))
(assert
 (and (distinct u v) true))
(assert
 (= x 1.0))
(assert
 (= u 0.0))
(assert
 (= v 1.0))
(check-sat)
