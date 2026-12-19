; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (<= x 1.0))
(assert
 (<= y 1.0))
(assert
 (> (- (+ x y) (* x y)) 1.0))
(check-sat)
