; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(assert
 (> a 0.0))
(assert
 (= x a))
(assert
 (= y a))
(assert
 (= z a))
(assert
 (let ((?x429 (+ x y)))
(and (distinct (+ ?x429 (* 2.0 z)) ?x429) true)))
(check-sat)
