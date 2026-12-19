; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun e () Real)
(declare-fun a () Real)
(assert
 (and (distinct d 0.0) true))
(assert
 (and (distinct e 0.0) true))
(assert
 (= (* (* e e) (+ a d)) (* (* e e) a)))
(check-sat)
