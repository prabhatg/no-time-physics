; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (and (distinct (* 3.0 (^ (* 6144.0 (^ x 3.0)) 2.0)) (* 2.0 (^ (* 384.0 (^ x 2.0)) 3.0))) true))
(check-sat)
