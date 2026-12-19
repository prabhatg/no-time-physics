; benchmark generated from python API
(set-info :status unknown)
(declare-fun n () Real)
(declare-fun p () Real)
(declare-fun e () Real)
(assert
 (= n 1000.0))
(assert
 (= (/ 1.0 2.0) p))
(assert
 (> e 0.0))
(assert
 (= (* (* n p) e) 1.0))
(check-sat)
