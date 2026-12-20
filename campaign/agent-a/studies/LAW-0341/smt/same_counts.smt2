; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= t 1.0))
(assert
 (= x 1.0))
(assert
 (= y 3.0))
(assert
 (and (distinct x y) true))
(assert
 (= (* t x) 1.0))
(check-sat)
