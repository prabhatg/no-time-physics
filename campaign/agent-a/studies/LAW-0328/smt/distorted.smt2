; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun d () Real)
(assert
 (= a 2.0))
(assert
 (> d (- a 1.0)))
(check-sat)
