; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (>= a (/ 7.0 2000.0)))
(assert
 (<= a (/ 9.0 2500.0)))
(assert
 (>= b (/ 101.0 10000.0)))
(assert
 (<= b (/ 51.0 5000.0)))
(assert
 (let ((?x57 (* (/ 6.0 5.0) a)))
(<= b ?x57)))
(check-sat)
