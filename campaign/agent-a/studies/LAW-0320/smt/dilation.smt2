; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= (+ (^ x 2.0) (^ y 2.0)) x))
(assert
 (= x 1.0))
(assert
 (and (distinct y 0.0) true))
(check-sat)
