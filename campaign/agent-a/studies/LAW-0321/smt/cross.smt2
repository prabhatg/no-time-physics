; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun b () Real)
(assert
 (<= x a))
(assert
 (<= y a))
(assert
 (>= a 0.0))
(assert
 (>= b 0.0))
(assert
 (let ((?x28 (* a b)))
 (let ((?x27 (* x y)))
 (<= ?x27 ?x28))))
(assert
 (let ((?x31 (+ a b)))
(let ((?x30 (+ x y)))
(> ?x30 ?x31))))
(check-sat)
