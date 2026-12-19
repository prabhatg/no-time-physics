; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun t () Real)
(declare-fun u () Real)
(assert
 (= a 10.0))
(assert
 (= b 1.0))
(assert
 (= t 10.0))
(assert
 (= u 1.0))
(assert
 (let ((?x106 (* b t)))
 (let ((?x89 (* a u)))
 (= ?x89 ?x106))))
(assert
 (and (distinct a b) true))
(check-sat)
