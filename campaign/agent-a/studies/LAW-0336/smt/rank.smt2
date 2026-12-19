; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun b () Real)
(assert
 (>= x (/ 99.0 100.0)))
(assert
 (< b (/ 1.0 2.0)))
(assert
 (< (ite (> (- x b) 0.0) (- x b) (- (- x b))) (/ 1.0 20.0)))
(check-sat)
