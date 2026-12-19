; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= a 0.0))
(assert
 (= (/ 1.0 10.0) b))
(assert
 (= x (+ 1.0 (* (* 12.0 a) a))))
(assert
 (= y (+ 1.0 (* (* 12.0 b) b))))
(assert
 (> y x))
(check-sat)
