; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun z () Real)
(assert
 (= (+ x y) 0.0))
(assert
 (= (+ y z) 0.0))
(assert
 (and (distinct x z) true))
(check-sat)
