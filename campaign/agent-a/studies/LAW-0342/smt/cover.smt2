; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun m () Real)
(assert
 (and (distinct x 0.0) true))
(assert
 (= y 0.0))
(assert
 (= (- x (* m y)) 0.0))
(check-sat)
