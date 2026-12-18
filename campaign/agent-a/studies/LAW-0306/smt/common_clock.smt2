; benchmark generated from python API
(set-info :status unknown)
(declare-fun z () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun t () Real)
(assert
 (= (+ x y) z))
(assert
 (let ((?x158 (* t z)))
(and (distinct (+ (* t x) (* t y)) ?x158) true)))
(check-sat)
