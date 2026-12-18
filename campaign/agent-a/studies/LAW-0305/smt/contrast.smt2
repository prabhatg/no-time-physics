; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun a () Real)
(assert
 (>= (- (* 2.0 a) (* 2.0 c)) 0.0))
(assert
 (> c a))
(check-sat)
