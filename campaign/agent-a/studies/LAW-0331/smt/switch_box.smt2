; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun b () Real)
(declare-fun v () Real)
(declare-fun w () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (>= k (/ 213.0 50000.0)))
(assert
 (<= k (/ 427.0 100000.0)))
(assert
 (= b (/ 1.0 4.0)))
(assert
 (>= v (/ 643.0 50.0)))
(assert
 (>= w (/ 261.0 10.0)))
(assert
 (let ((?x123 (- x y)))
 (>= ?x123 (/ 661.0 10000.0))))
(assert
 (>= (* k (+ v w)) (* (* (* b v) w) (^ (- x y) 2.0))))
(check-sat)
