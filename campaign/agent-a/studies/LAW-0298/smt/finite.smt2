; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun p () Real)
(assert
 (>= x 0.0))
(assert
 (<= (* x 999889.0) 28.0))
(assert
 (<= y (* 6.0 (+ x (/ 157.0 500000.0)))))
(assert
 (>= p 0.0))
(assert
 (<= p (+ (* 100.0 y) (/ 3.0 500000.0))))
(assert
 (>= (/ 19.0 20.0) (- 1.0 (* p p))))
(check-sat)
