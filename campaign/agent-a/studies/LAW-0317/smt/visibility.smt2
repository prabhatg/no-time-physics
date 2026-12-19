; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun r () Real)
(assert
 (= (+ (* r r) (* t t)) 1.0))
(assert
 (and (distinct (+ (^ (+ 1.0 r) 2.0) (* t t)) (* 2.0 (+ 1.0 r))) true))
(check-sat)
