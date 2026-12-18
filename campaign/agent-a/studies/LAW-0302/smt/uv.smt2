; benchmark generated from python API
(set-info :status unknown)
(declare-fun z () Real)
(declare-fun m () Real)
(declare-fun y () Real)
(assert
 (> z 0.0))
(assert
 (<= (* (* z z) y) m))
(assert
 (< m z))
(assert
 (>= (* y z) 1.0))
(check-sat)
