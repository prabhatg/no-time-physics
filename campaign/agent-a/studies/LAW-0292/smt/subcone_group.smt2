; benchmark generated from python API
(set-info :status unknown)
(declare-fun s () Real)
(declare-fun d () Real)
(assert
 (>= s 0.0))
(assert
 (>= d 1.0))
(assert
 (> (* (* 2.0 d) s) (^ (+ d s) 3.0)))
(check-sat)
