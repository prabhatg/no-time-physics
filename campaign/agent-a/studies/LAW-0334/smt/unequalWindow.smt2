; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= x 3.0))
(assert
 (= y 4.0))
(assert
 (let ((?x75 (* 4.0 x)))
 (= ?x75 (* 3.0 y))))
(assert
 (and (distinct x y) true))
(check-sat)
