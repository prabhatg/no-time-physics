; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (= t 6.0))
(assert
 (= y 1.0))
(assert
 (= x (* (- 1.0 (/ t 6.0)) y)))
(assert
 (= x 0.0))
(check-sat)
