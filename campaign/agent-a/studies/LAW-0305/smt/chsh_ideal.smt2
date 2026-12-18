; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun e () Real)
(assert
 (= (* x x) 8.0))
(assert
 (> x 0.0))
(assert
 (<= e (/ 2071.0 20000.0)))
(assert
 (<= x (+ 2.0 (* 8.0 e))))
(check-sat)
