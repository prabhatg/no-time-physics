; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun t () Real)
(declare-fun c () Real)
(assert
 (< d 0.0))
(assert
 (> t 0.0))
(assert
 (> c 0.0))
(assert
 (let ((?x123 (+ (* (* (* (- 24.0) t) t) d) (* (* 27.0 (^ t 3.0)) c))))
(<= ?x123 0.0)))
(check-sat)
