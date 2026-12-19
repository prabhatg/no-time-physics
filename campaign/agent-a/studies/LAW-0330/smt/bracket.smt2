; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (< (/ 9.0 25.0) x))
(assert
 (> (/ 16.0 25.0) x))
(assert
 (= (- (+ (* x x) (* 6.0 x)) 3.0) 0.0))
(check-sat)
