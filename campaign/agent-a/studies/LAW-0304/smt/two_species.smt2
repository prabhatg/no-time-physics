; benchmark generated from python API
(set-info :status unknown)
(declare-fun e () Real)
(declare-fun x () Real)
(assert
 (> e 0.0))
(assert
 (= (* (* 4.0 e) x) 1.0))
(assert
 (= (* (* 8.0 e) x) 1.0))
(check-sat)
