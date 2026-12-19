; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun a () Real)
(assert
 (= a c))
(assert
 (and (distinct a 0.0) true))
(assert
 (= (* 4.0 a) (* 2.0 (+ a c))))
(check-sat)
