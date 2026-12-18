; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> x 0.0))
(assert
 (< x 1.0))
(assert
 (let ((?x26 (* x x)))
 (= y ?x26)))
(assert
 (> y 0.0))
(assert
 (and (distinct y x) true))
(check-sat)
