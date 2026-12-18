; benchmark generated from python API
(set-info :status unknown)
(declare-fun e () Real)
(declare-fun r () Real)
(declare-fun s () Real)
(assert
 (> e 0.0))
(assert
 (= (+ (* s s) (* e e)) (+ (* s s) (* (* r e) e))))
(assert
 (and (distinct r 1.0) true))
(check-sat)
