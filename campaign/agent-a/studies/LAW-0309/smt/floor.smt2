; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun v () Real)
(declare-fun t () Real)
(assert
 (>= (* 15.0 r) 2.0))
(assert
 (<= (* 3.0 v) 19.0))
(assert
 (>= t 0.0))
(assert
 (let ((?x77 (^ r 3.0)))
 (<= ?x77 (* (* (* 4.0 t) t) v))))
(assert
 (<= (* 100000.0 t) 967.0))
(check-sat)
