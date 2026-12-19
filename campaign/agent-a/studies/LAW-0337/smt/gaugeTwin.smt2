; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> a 0.0))
(assert
 (> b a))
(assert
 (= (* x (+ 2.0 a)) 2.0))
(assert
 (= (* y (+ 2.0 b)) 2.0))
(assert
 (<= x y))
(check-sat)
