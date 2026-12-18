; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (= x (/ 1.0 2.0)))
(assert
 (= y (/ 1.0 2.0)))
(assert
 (= a (/ 527.0 1000.0)))
(assert
 (= b (/ 433.0 500.0)))
(assert
 (<= (* x a) (/ 527.0 1000.0)))
(assert
 (<= (* y b) (/ 527.0 1000.0)))
(check-sat)
