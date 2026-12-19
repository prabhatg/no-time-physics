; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= (/ 1.0 2.0) x))
(assert
 (= (- (/ 1.0 2.0)) y))
(assert
 (= (^ (+ x y) 2.0) 0.0))
(assert
 (= (- x y) 1.0))
(check-sat)
