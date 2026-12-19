; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun q () Real)
(assert
 (> b 0.0))
(assert
 (= (* q (+ 1.0 b)) b))
(assert
 (or (<= q 0.0) (>= q 1.0)))
(check-sat)
