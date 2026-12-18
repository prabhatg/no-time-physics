; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Int)
(assert
 (>= a 0))
(assert
 (< a 32))
(assert
 (= (mod a 4) 0))
(assert
 (let ((?x73 (mod a 32)))
(and (distinct ?x73 0) true)))
(check-sat)
