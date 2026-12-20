; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(assert
 (= a 3.0))
(assert
 (= b 0.0))
(assert
 (= c 1.0))
(assert
 (let ((?x51 (* a c)))
(let ((?x34 (* a b)))
(and (distinct ?x34 ?x51) true))))
(check-sat)
