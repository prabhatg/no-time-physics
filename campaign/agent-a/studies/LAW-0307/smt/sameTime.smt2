; benchmark generated from python API
(set-info :status unknown)
(declare-fun h () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun t () Real)
(assert
 (= (+ x y) h))
(assert
 (let ((?x89 (* h t)))
(and (distinct (+ (* t x) (* t y)) ?x89) true)))
(check-sat)
