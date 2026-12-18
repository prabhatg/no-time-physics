; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (let ((?x49 (* a b)))
 (and (distinct ?x49 0.0) true)))
(assert
 (= (+ (+ (* a a) (* b b)) (* (* (* 2.0 a) b) x)) (+ (+ (* a a) (* b b)) (* (* (* 2.0 a) b) y))))
(assert
 (and (distinct x y) true))
(check-sat)
