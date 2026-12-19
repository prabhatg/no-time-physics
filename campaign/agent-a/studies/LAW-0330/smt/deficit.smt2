; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun y () Real)
(assert
 (= a 1.0))
(assert
 (> b 0.0))
(assert
 (= y (- a (/ b 4.0))))
(assert
 (= (/ 9.0 10.0) y))
(check-sat)
