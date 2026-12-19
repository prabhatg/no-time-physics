; benchmark generated from python API
(set-info :status unknown)
(declare-fun h () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (> h 0.0))
(assert
 (> b a))
(assert
 (> a 0.0))
(assert
 (<= (* (+ a h) b) (* a (+ b h))))
(check-sat)
