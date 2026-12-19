; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun y () Real)
(declare-fun h () Real)
(assert
 (= a 0.0))
(assert
 (= y 0.0))
(assert
 (= (* 4.0 h) (+ (* 4.0 a) (* 3.0 y))))
(assert
 (> h 0.0))
(check-sat)
