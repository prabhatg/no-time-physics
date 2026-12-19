; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun q () Real)
(assert
 (> p 0.0))
(assert
 (> q 0.0))
(assert
 (and (distinct (* p q) (* q p)) true))
(check-sat)
