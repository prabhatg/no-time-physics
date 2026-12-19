; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun d () Real)
(declare-fun c () Real)
(declare-fun x () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (< c d))
(assert
 (= (* (+ a b) x) (+ (* a c) (* b d))))
(assert
 (or (<= x c) (>= x d)))
(check-sat)
