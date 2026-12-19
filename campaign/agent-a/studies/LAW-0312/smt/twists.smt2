; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun c () Real)
(assert
 (let ((?x163 (* a b)))
 (< ?x163 0.0)))
(assert
 (let ((?x99 (* b c)))
 (< ?x99 0.0)))
(assert
 (< (* c a) 0.0))
(check-sat)
