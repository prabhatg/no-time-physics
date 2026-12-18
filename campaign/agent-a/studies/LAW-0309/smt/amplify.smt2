; benchmark generated from python API
(set-info :status unknown)
(declare-fun v () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (= (- (+ x y) v) 1.0))
(assert
 (>= y 0.0))
(assert
 (< v (- x 1.0)))
(check-sat)
