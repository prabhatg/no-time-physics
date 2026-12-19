; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun d () Real)
(declare-fun c () Real)
(assert
 (= a b))
(assert
 (= c d))
(assert
 (< a c))
(assert
 (< d b))
(check-sat)
