; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (= (+ (* a a) (* b b)) 1.0))
(assert
 (let ((?x224 (* x y)))
(and (distinct (+ (* (* a x) (* a y)) (* (* b x) (* b y))) ?x224) true)))
(check-sat)
