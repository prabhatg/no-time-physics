; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun b () Real)
(declare-fun y () Real)
(assert
 (> x 0.0))
(assert
 (<= (* (* x x) y) b))
(assert
 (< b x))
(assert
 (>= (* y x) 1.0))
(check-sat)
