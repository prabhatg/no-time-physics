; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= x 1.0))
(assert
 (= y 2.0))
(assert
 (and (distinct x y) true))
(assert
 (= (* (^ x 2.0) y) 2.0))
(check-sat)
