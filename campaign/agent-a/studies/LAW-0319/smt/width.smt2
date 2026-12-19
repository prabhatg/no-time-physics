; benchmark generated from python API
(set-info :status unknown)
(declare-fun m () Real)
(declare-fun r () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (> m 0.0))
(assert
 (> r 0.0))
(assert
 (> a 0.0))
(assert
 (> b a))
(assert
 (>= (/ m (* r b)) (/ m (* r a))))
(check-sat)
