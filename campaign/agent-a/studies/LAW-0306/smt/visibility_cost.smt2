; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (>= x 0.0))
(assert
 (>= y 0.0))
(assert
 (let ((?x108 (* x x)))
 (<= ?x108 (* (* 2.0 y) y))))
(assert
 (let ((?x213 (* (/ 283.0 200.0) y)))
(> x ?x213)))
(check-sat)
