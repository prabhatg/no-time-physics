; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun m () Real)
(declare-fun x () Real)
(declare-fun v () Real)
(assert
 (>= t 0.0))
(assert
 (>= m 0.0))
(assert
 (> x 0.0))
(assert
 (= x (* 3.0 (+ t m))))
(assert
 (= (* v x) t))
(assert
 (let ((?x71 (* 3.0 v)))
(> ?x71 1.0)))
(check-sat)
