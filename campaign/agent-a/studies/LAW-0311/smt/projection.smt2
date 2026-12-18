; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (= a (+ b c)))
(assert
 (>= c 0.0))
(assert
 (> b a))
(check-sat)
