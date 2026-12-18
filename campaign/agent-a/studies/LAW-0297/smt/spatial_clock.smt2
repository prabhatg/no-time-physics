; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(assert
 (> t 0.0))
(assert
 (< t 1.0))
(assert
 (>= (^ (- 1.0 t) 4.0) (* (^ (- 1.0 t) 3.0) (+ 1.0 t))))
(check-sat)
