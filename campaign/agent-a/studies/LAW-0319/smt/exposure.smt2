; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun p () Real)
(declare-fun q () Real)
(assert
 (= t 1.0))
(assert
 (= a 1.0))
(assert
 (= b 1.0))
(assert
 (let ((?x191 (* a t)))
 (= p ?x191)))
(assert
 (= q (* (* b t) 2.0)))
(assert
 (let ((?x271 (* b p)))
(let ((?x231 (* a q)))
(and (distinct ?x231 ?x271) true))))
(check-sat)
