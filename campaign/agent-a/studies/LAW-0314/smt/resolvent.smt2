; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (> x 0.0))
(assert
 (= a (+ (- 1.0 (* 2.0 x)) (* x x))))
(assert
 (= b (+ (- 1.0 (* 2.0 x)) (/ (* x x) 2.0))))
(assert
 (= a b))
(check-sat)
