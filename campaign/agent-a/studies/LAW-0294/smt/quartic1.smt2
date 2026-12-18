; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(assert
 (> t 0.0))
(assert
 (> (/ 1.0 2.0) t))
(assert
 (let ((?x51 (+ (- (* 19.0 (^ t 8.0)) (* 24.0 (^ t 4.0))) (* 24.0 (^ t 2.0)))))
(<= (+ ?x51 13.0) 0.0)))
(check-sat)
