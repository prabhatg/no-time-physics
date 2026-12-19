; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= a 3.0))
(assert
 (= b a))
(assert
 (let ((?x9337 (* 2.0 a)))
 (= x ?x9337)))
(assert
 (= y (+ (* 2.0 a) 1.0)))
(assert
 (and (distinct x y) true))
(check-sat)
