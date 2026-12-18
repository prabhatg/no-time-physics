; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun e () Real)
(declare-fun t () Real)
(assert
 (and (distinct d 0.0) true))
(assert
 (> e 0.0))
(assert
 (and (distinct t 0.0) true))
(assert
 (= (* (* e t) d) 0.0))
(check-sat)
