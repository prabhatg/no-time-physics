; benchmark generated from python API
(set-info :status unknown)
(declare-fun s () Real)
(declare-fun e () Real)
(declare-fun r () Real)
(assert
 (= s 1.0))
(assert
 (= e 0.0))
(assert
 (= (+ (* s s) (* e e)) (+ (* s s) (* (* r e) e))))
(assert
 (= r (/ 1.0 2.0)))
(check-sat)
