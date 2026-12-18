; benchmark generated from python API
(set-info :status unknown)
(declare-fun e () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun w () Real)
(assert
 (= e (/ 17.0 20.0)))
(assert
 (= x (/ 9.0 10.0)))
(assert
 (= y (/ 23.0 25.0)))
(assert
 (= w (/ (+ x y) 2.0)))
(assert
 (> (* (* (* e e) w) w) (* 4.0 (- 1.0 e))))
(check-sat)
