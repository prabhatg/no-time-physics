; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (and (distinct x 0.0) true))
(assert
 (and (distinct y 0.0) true))
(assert
 (= (+ (* a x) (* b y)) 0.0))
(assert
 (= (+ (* (* a x) x) (* (* b y) y)) 0.0))
(assert
 (let ((?x53 (+ a b)))
(and (distinct ?x53 0.0) true)))
(check-sat)
