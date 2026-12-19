; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun t () Real)
(assert
 (= (* a 100.0) 56.0))
(assert
 (= (* b 100.0) 144.0))
(assert
 (= t 1.0))
(assert
 (let ((?x92 (* 2.0 t)))
(let ((?x118 (+ a b)))
(and (distinct ?x118 ?x92) true))))
(check-sat)
