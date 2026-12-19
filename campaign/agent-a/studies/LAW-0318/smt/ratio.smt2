; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun r () Real)
(declare-fun q () Real)
(declare-fun x () Real)
(declare-fun b () Real)
(declare-fun y () Real)
(assert
 (let ((?x486 (* r a)))
 (let ((?x347 (* x q)))
 (= ?x347 ?x486))))
(assert
 (let ((?x509 (* y q)))
 (= ?x509 (* r b))))
(assert
 (let ((?x474 (* y a)))
 (let ((?x520 (* x b)))
 (and (distinct ?x520 ?x474) true))))
(assert
 (> q 0.0))
(check-sat)
