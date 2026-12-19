; benchmark generated from python API
(set-info :status unknown)
(declare-fun e () Real)
(declare-fun n () Real)
(declare-fun p () Real)
(declare-fun f () Real)
(assert
 (> e 0.0))
(assert
 (> n 0.0))
(assert
 (> p 0.0))
(assert
 (>= f 0.0))
(assert
 (<= (+ f (* (* n p) e)) 0.0))
(check-sat)
