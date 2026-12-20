; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun v () Real)
(declare-fun a () Real)
(declare-fun y () Real)
(declare-fun b () Real)
(assert
 (or (and (= a 0.0) (= (/ 32.0 81.0) v) (= (/ 10457.0 6561.0) x))))
(assert
 (or (and (= b 0.0) (= (/ 32.0 81.0) v) (= (/ 10457.0 6561.0) y))))
(assert
 (< x y))
(check-sat)
