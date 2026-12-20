; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (let ((?x104 (* a b)))
 (and (distinct ?x104 1.0) true)))
(assert
 (> (^ (- (* a b) 1.0) 2.0) 1.0))
(check-sat)
