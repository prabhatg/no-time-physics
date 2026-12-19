; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (= x (- 1.0)))
(assert
 (= y 1.0))
(assert
 (= a b))
(assert
 (> a 0.0))
(assert
 (= (+ (* a x) (* b y)) 0.0))
(assert
 (let ((?x53 (+ a b)))
(and (distinct ?x53 0.0) true)))
(check-sat)
