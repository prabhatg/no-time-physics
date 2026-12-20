; benchmark generated from python API
(set-info :status unknown)
(declare-fun n () Real)
(declare-fun e () Real)
(declare-fun a () Real)
(declare-fun x () Real)
(assert
 (= n 4.0))
(assert
 (= (/ 1.0 4.0) e))
(assert
 (= a 1.0))
(assert
 (= x 200.0))
(assert
 (<= x (+ a (* (* n x) e))))
(check-sat)
