; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun a () Real)
(declare-fun d () Real)
(declare-fun b () Real)
(assert
 (= a c))
(assert
 (= b (+ d 1.0)))
(assert
 (and (distinct b d) true))
(check-sat)
