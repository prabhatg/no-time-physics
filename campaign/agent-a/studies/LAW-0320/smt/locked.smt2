; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun t () Real)
(assert
 (= x 1.0))
(assert
 (= y 1.0))
(assert
 (= t 3.0))
(assert
 (= (* (- x y) t) 0.0))
(check-sat)
