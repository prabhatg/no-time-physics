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
 (= (/ 1.0 2.0) b))
(assert
 (let ((?x43 (* b y)))
(let ((?x44 (* a x)))
(= ?x44 ?x43))))
(check-sat)
