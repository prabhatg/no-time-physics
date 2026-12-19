; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun k () Real)
(assert
 (= x y))
(assert
 (= y 1.0))
(assert
 (= k 1.0))
(assert
 (and (distinct (* x k) 0.0) true))
(check-sat)
