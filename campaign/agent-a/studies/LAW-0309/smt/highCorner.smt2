; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (= x 0.0))
(assert
 (= y 0.0))
(assert
 (= a 1.0))
(assert
 (= b (- 1.0)))
(assert
 (= (+ (* x x) (* a a)) 1.0))
(assert
 (= (+ (* y y) (* b b)) 1.0))
(check-sat)
