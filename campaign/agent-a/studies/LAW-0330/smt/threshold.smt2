; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (>= x 0.0))
(assert
 (> y x))
(assert
 (= (- (+ (* x x) (* 6.0 x)) 3.0) 0.0))
(assert
 (= (- (+ (* y y) (* 6.0 y)) 3.0) 0.0))
(check-sat)
