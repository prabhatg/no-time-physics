; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (= (+ (* a a) (* b b)) 1.0))
(assert
 (let ((?x44 (+ (^ (- (* a x) (* b y)) 2.0) (^ (+ (* b x) (* a y)) 2.0))))
(and (distinct ?x44 (+ (* x x) (* y y))) true)))
(check-sat)
