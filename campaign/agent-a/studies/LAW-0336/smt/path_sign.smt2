; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (and (distinct x y) true))
(assert
 (> a 0.0))
(assert
 (< b 0.0))
(assert
 (let ((?x92 (- (^ (+ (* a x) (* b y)) 2.0) (* (+ a b) (+ (* (* a x) x) (* (* b y) y))))))
(> ?x92 0.0)))
(check-sat)
