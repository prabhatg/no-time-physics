; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (> c a))
(assert
 (>= d b))
(assert
 (>= (* (* (^ (+ a b) 2.0) a) b) (* (* (^ (+ c d) 2.0) c) d)))
(check-sat)
