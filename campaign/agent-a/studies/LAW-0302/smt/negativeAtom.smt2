; benchmark generated from python API
(set-info :status unknown)
(declare-fun m () Real)
(declare-fun z () Real)
(assert
 (> m 0.0))
(assert
 (> z 0.0))
(assert
 (>= m (+ z m)))
(check-sat)
