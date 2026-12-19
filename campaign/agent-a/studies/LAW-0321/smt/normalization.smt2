; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun p () Real)
(declare-fun q () Real)
(assert
 (>= a 0.0))
(assert
 (>= b 0.0))
(assert
 (>= p a))
(assert
 (>= q b))
(assert
 (let ((?x28 (* a b)))
(let ((?x61 (* p q)))
(< ?x61 ?x28))))
(check-sat)
