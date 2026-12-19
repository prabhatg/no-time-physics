; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun v () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun a () Real)
(assert
 (let ((?x82 (+ (+ (* v (- (* (- x) a) (* y b))) (* (* a v) x)) (* (* b v) y))))
(and (distinct ?x82 0.0) true)))
(check-sat)
