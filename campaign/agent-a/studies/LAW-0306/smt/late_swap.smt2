; benchmark generated from python API
(set-info :status unknown)
(declare-fun e () Real)
(declare-fun d () Real)
(declare-fun t () Real)
(assert
 (> e 0.0))
(assert
 (= d 0.0))
(assert
 (> t 0.0))
(assert
 (= (* (* e t) d) 0.0))
(check-sat)
