; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> x 1.0))
(assert
 (let ((?x229 (* x x)))
 (= y ?x229)))
(assert
 (<= y 1.0))
(check-sat)
