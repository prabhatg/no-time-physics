; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(assert
 (>= a 0.0))
(assert
 (<= a 4.0))
(assert
 (< (* 2.0 (- 4.0 a)) 0.0))
(check-sat)
