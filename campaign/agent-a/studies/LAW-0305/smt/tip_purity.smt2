; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(assert
 (> a 0.0))
(assert
 (= b (/ a 2.0)))
(assert
 (= (* (* 2.0 a) c) 1.0))
(assert
 (and (distinct (* (* 4.0 b) c) 1.0) true))
(check-sat)
