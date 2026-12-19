; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun p () Real)
(declare-fun a () Real)
(declare-fun q () Real)
(declare-fun b () Real)
(assert
 (> t 0.0))
(assert
 (let ((?x191 (* a t)))
 (= ?x191 p)))
(assert
 (let ((?x68 (* b t)))
 (= ?x68 q)))
(assert
 (let ((?x271 (* b p)))
(let ((?x231 (* a q)))
(and (distinct ?x231 ?x271) true))))
(check-sat)
