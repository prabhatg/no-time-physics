; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (= x 1.0))
(assert
 (= y 2.0))
(assert
 (= (/ 1.0 4.0) a))
(assert
 (= (/ 1.0 2.0) b))
(assert
 (< a 1.0))
(assert
 (< b 1.0))
(assert
 (> (* (+ (* x a) (* y b)) 2.0) (* (+ x y) (+ a b))))
(check-sat)
