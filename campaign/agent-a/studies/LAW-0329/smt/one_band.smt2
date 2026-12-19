; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= (/ 1.0 6.0) a))
(assert
 (= x 0.0))
(assert
 (and (distinct y x) true))
(assert
 (= (^ (- a x) 2.0) (^ (- a y) 2.0)))
(check-sat)
