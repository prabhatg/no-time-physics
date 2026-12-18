; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun x () Real)
(assert
 (> d 0.0))
(assert
 (>= (^ (+ x (* 2.0 d)) 2.0) (+ (* 4.0 (^ (+ 1.0 d) 2.0)) (* x x))))
(assert
 (< (* (- x 2.0) d) 1.0))
(check-sat)
