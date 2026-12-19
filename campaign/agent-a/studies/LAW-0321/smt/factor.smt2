; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= a 2.0))
(assert
 (= b 1.0))
(assert
 (= x 1.0))
(assert
 (= y 2.0))
(assert
 (let ((?x32 (* x y)))
 (let ((?x92 (* a b)))
 (= ?x92 ?x32))))
(assert
 (and (distinct a x) true))
(check-sat)
