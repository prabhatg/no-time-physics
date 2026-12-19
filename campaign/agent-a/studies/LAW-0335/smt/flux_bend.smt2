; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun t () Real)
(assert
 (> a 0.0))
(assert
 (> b a))
(assert
 (> t 0.0))
(assert
 (= (* (* (* 2.0 a) t) t) (* (* (* 2.0 b) t) t)))
(check-sat)
