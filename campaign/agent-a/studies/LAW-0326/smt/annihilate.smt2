; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun t () Real)
(assert
 (= r 1.0))
(assert
 (= (- (/ 1.0 2.0)) t))
(assert
 (and (distinct (+ (* r r) (* (* 2.0 r) t)) 0.0) true))
(check-sat)
