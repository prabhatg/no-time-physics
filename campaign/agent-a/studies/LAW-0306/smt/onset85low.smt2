; benchmark generated from python API
(set-info :status unknown)
(declare-fun e () Real)
(declare-fun v () Real)
(assert
 (= e (/ 17.0 20.0)))
(assert
 (>= v 0.0))
(assert
 (= (* (* 4.0 v) v) 3.0))
(assert
 (> (* (* (* e e) v) v) (* 4.0 (- 1.0 e))))
(check-sat)
