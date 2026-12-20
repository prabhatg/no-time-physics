; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (= (+ x y) 0.0))
(assert
 (= (- x y) 0.0))
(assert
 (and (distinct x 0.0) true))
(check-sat)
