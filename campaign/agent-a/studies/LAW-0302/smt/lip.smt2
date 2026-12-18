; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (> x 0.0))
(assert
 (>= a (/ 1.0 25.0)))
(assert
 (= b (* (- x) a)))
(assert
 (>= b 0.0))
(check-sat)
