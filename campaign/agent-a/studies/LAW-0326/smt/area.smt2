; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun e () Real)
(assert
 (= (* 5.0 x) 2.0))
(assert
 (= (* 100.0 e) 1.0))
(assert
 (> (- (* (* 2.0 x) x) (* 2.0 e)) 0.0))
(check-sat)
