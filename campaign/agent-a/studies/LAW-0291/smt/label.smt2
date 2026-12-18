; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (= x 2.0))
(assert
 (= y 3.0))
(assert
 (let ((?x110 (* 2.0 a)))
 (= ?x110 x)))
(assert
 (= b (* 2.0 y)))
(assert
 (let ((?x141 (* x y)))
(let ((?x37 (* a b)))
(= ?x37 ?x141))))
(check-sat)
