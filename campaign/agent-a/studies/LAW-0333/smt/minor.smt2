; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (> a b))
(assert
 (> b 0.0))
(assert
 (let ((?x69 (* b b)))
(let ((?x89 (* a a)))
(<= ?x89 ?x69))))
(check-sat)
