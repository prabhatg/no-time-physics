; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (> x 0.0))
(assert
 (< x 1.0))
(assert
 (let ((?x38 (* x x)))
(>= ?x38 x)))
(check-sat)
