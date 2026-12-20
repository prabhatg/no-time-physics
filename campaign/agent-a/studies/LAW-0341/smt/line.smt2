; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (= x (* (- 1.0 1.0) y)))
(assert
 (and (distinct x 0.0) true))
(check-sat)
