; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= x 4.0))
(assert
 (= y 3.0))
(assert
 (= (* (+ 9.0 (* 2.0 x)) (- 9.0 (* 2.0 y))) (* (+ 9.0 (* 2.0 y)) (- 9.0 (* 2.0 x)))))
(check-sat)
