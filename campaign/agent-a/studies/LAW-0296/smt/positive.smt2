; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(assert
 (>= t 0.0))
(assert
 (<= t 1.0))
(assert
 (>= (+ (* (* 8.0 t) t) (* 14.0 t)) 1.0))
(assert
 (let ((?x51 (- (- (^ (- 1.0 t) 2.0) (* (* 21.0 t) t)) (* (* 12.0 t) (- 1.0 t)))))
(> ?x51 0.0)))
(check-sat)
