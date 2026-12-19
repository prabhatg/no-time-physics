; benchmark generated from python API
(set-info :status unknown)
(declare-fun e () Real)
(declare-fun n () Real)
(declare-fun p () Real)
(declare-fun b () Real)
(assert
 (> e 0.0))
(assert
 (> n 0.0))
(assert
 (>= p 0.0))
(assert
 (<= (* (* n p) e) b))
(assert
 (> p (/ b (* n e))))
(check-sat)
