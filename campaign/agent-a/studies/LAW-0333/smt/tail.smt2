; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun m () Real)
(assert
 (>= a 0.0))
(assert
 (>= b 0.0))
(assert
 (<= (* 2.0 b) a))
(assert
 (<= m 2.0))
(assert
 (> m 0.0))
(assert
 (> (* m b) a))
(check-sat)
