; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun t () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (and (distinct a b) true))
(assert
 (> t 0.0))
(assert
 (let ((?x72 (* b t)))
(let ((?x68 (* a t)))
(= ?x68 ?x72))))
(check-sat)
