; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> x (/ 49.0 50.0)))
(assert
 (< y (/ 91.0 100.0)))
(assert
 (< (ite (> (- x y) 0.0) (- x y) (- (- x y))) (/ 1.0 20.0)))
(check-sat)
