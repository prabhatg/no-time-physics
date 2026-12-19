; benchmark generated from python API
(set-info :status unknown)
(declare-fun z () Real)
(declare-fun w () Real)
(declare-fun r () Real)
(assert
 (> z 0.0))
(assert
 (> w 0.0))
(assert
 (> (* (* (- (* 2.0 r) (* (* r r) z)) z) w) w))
(check-sat)
