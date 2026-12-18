; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (and (distinct x 0.0) true))
(assert
 (= (+ x y) 0.0))
(assert
 (= x 1.0))
(check-sat)
