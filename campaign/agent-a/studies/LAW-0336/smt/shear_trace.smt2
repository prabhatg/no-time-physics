; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> x (/ 973.0 1000.0)))
(assert
 (< x (/ 39.0 40.0)))
(assert
 (> y (/ 21.0 1000.0)))
(assert
 (< y (/ 23.0 1000.0)))
(assert
 (< (ite (> (- x y) 0.0) (- x y) (- (- x y))) (/ 1.0 20.0)))
(check-sat)
