; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (< x 1.0))
(assert
 (> y 6.0))
(assert
 (>= a 0.0))
(assert
 (<= a 1.0))
(assert
 (= (/ 27.0 5.0) (+ (* a x) (* (- 1.0 a) y))))
(check-sat)
