; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (let ((?x171 (* a b)))
 (let ((?x48 (+ 1.0 ?x171)))
 (> ?x48 0.0))))
(assert
 (= a 0.0))
(assert
 (let ((?x171 (* a b)))
(let ((?x48 (+ 1.0 ?x171)))
(and (distinct ?x48 1.0) true))))
(check-sat)
