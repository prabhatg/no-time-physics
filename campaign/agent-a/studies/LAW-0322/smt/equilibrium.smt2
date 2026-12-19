; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun k () Real)
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (> k 0.0))
(assert
 (and (distinct (* (* x k) y) (* (* y k) x)) true))
(check-sat)
