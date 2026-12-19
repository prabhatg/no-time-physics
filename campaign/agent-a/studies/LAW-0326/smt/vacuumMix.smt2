; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(assert
 (= a 0.0))
(assert
 (let ((?x29 (* b b)))
 (let ((?x28 (* a c)))
 (>= ?x28 ?x29))))
(assert
 (and (distinct b 0.0) true))
(check-sat)
