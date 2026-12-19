; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun x () Real)
(declare-fun b () Real)
(declare-fun y () Real)
(assert
 (= x (* 2.0 a)))
(assert
 (= y b))
(assert
 (= a 1.0))
(assert
 (= b 1.0))
(assert
 (let ((?x474 (* y a)))
(let ((?x520 (* x b)))
(and (distinct ?x520 ?x474) true))))
(check-sat)
