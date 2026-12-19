; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(assert
 (> a 0.0))
(assert
 (> b a))
(assert
 (> c 0.0))
(assert
 (= b (+ a c)))
(check-sat)
