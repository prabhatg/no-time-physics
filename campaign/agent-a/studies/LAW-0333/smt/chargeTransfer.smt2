; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= x 1.0))
(assert
 (= y (- 1.0)))
(assert
 (= (+ x y) 0.0))
(assert
 (and (distinct x 0.0) true))
(check-sat)
