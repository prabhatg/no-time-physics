; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (> x 0.0))
(assert
 (< x 1.0))
(assert
 (>= (- (^ (- 1.0 (* x x)) 3.0)) (* x (+ 1.0 (* x x)))))
(check-sat)
