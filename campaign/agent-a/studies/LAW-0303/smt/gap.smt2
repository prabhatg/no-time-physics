; benchmark generated from python API
(set-info :status unknown)
(declare-fun e () Real)
(declare-fun m () Real)
(assert
 (> e 0.0))
(assert
 (> m 0.0))
(assert
 (<= (* e m) 0.0))
(check-sat)
