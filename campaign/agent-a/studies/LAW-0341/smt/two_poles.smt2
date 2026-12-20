; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun t () Real)
(declare-fun x () Real)
(assert
 (and (distinct y 0.0) true))
(assert
 (= (+ 1.0 (* x t)) 0.0))
(assert
 (= (* y t) 0.0))
(check-sat)
