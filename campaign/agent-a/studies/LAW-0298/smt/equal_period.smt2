; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun t () Real)
(declare-fun u () Real)
(assert
 (= x 1.0))
(assert
 (= y 2.0))
(assert
 (and (distinct x y) true))
(assert
 (= t 1.0))
(assert
 (= u 1.0))
(assert
 (= t u))
(check-sat)
