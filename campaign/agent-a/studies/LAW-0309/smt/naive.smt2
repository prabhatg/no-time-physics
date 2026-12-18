; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (= (+ (* x x) (* y y)) 0.0))
(assert
 (= (+ (* x x) (* a a)) 1.0))
(assert
 (= (+ (* y y) (* b b)) 1.0))
(assert
 (or (and (distinct (* a a) 1.0) true) (and (distinct (* b b) 1.0) true)))
(check-sat)
