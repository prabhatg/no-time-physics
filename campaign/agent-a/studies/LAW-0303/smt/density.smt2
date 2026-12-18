; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun z () Real)
(assert
 (> c 0.0))
(assert
 (> (* z c) 0.0))
(assert
 (<= z 0.0))
(check-sat)
