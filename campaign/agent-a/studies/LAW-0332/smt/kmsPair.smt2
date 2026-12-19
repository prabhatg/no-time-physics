; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun r () Real)
(assert
 (> b 0.0))
(assert
 (= (* r (+ 1.0 b)) b))
(assert
 (>= r 1.0))
(check-sat)
