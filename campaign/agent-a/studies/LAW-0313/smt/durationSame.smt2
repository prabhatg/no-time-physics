; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun q () Real)
(declare-fun r () Real)
(declare-fun s () Real)
(assert
 (= p 1.0))
(assert
 (= q 4.0))
(assert
 (= r 2.0))
(assert
 (= s 2.0))
(assert
 (let ((?x5468 (* r s)))
 (let ((?x1824 (* p q)))
 (= ?x1824 ?x5468))))
(assert
 (let ((?x28229 (+ r s)))
(let ((?x5548 (+ p q)))
(and (distinct ?x5548 ?x28229) true))))
(check-sat)
