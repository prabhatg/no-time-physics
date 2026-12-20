; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun t () Real)
(assert
 (> x 0.0))
(assert
 (and (distinct (/ 1.0 6.0) x) true))
(assert
 (= (* (* 2.0 x) t) (+ (* 6.0 x) 1.0)))
(assert
 (>= (* (- 1.0 (* x t)) (- 6.0 t)) 0.0))
(check-sat)
