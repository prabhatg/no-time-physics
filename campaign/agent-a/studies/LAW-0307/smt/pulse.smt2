; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (let ((?x162 (* x y)))
 (= ?x162 x)))
(assert
 (and (distinct y 1.0) true))
(check-sat)
