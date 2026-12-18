; benchmark generated from python API
(set-info :status unknown)
(declare-fun e () Real)
(declare-fun y () Real)
(assert
 (= e (/ 9.0 10.0)))
(assert
 (= (* 2.0 y) 1.0))
(assert
 (<= (* (* e e) y) (* 4.0 (- 1.0 e))))
(check-sat)
