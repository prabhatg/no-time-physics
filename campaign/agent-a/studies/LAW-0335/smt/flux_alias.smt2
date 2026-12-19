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
 (= a 1.0))
(assert
 (= b 2.0))
(assert
 (let ((?x144 (* b x)))
(let ((?x37 (* a y)))
(= ?x37 ?x144))))
(check-sat)
