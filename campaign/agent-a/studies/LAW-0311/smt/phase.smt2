; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (= (+ (* x x) (* y y)) 1.0))
(assert
 (and (distinct (+ (^ (+ a (* b x)) 2.0) (^ (* b y) 2.0)) (+ (+ (* a a) (* b b)) (* (* (* 2.0 a) b) x))) true))
(check-sat)
