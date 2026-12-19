; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= a 1.0))
(assert
 (= (/ 9.0 10.0) b))
(assert
 (= (/ 1.0 5.0) x))
(assert
 (= (/ 1.0 10.0) y))
(assert
 (> a b))
(assert
 (> x y))
(assert
 (< (+ a (* 9.0 x)) (+ (* 9.0 b) y)))
(check-sat)
