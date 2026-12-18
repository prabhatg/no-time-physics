; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun r () Real)
(declare-fun e () Real)
(assert
 (let ((?x34 (* (/ 1873.0 2673.0) a)))
 (= r ?x34)))
(assert
 (>= r (- 1.0 e)))
(assert
 (<= a (+ 1.0 e)))
(assert
 (> (/ 400.0 2273.0) e))
(check-sat)
