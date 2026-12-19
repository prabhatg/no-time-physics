; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (>= a 0.0))
(assert
 (>= b 0.0))
(assert
 (>= x a))
(assert
 (>= y b))
(assert
 (let ((?x24987 (* a b)))
(let ((?x916 (* x y)))
(< ?x916 ?x24987))))
(check-sat)
