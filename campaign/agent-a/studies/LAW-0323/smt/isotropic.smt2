; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (>= x 0.0))
(assert
 (>= y 0.0))
(assert
 (< (+ (+ 1.0 (* x x)) (* y y)) 1.0))
(check-sat)
