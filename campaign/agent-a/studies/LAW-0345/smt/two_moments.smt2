; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun d () Real)
(declare-fun c () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (and (distinct x y) true))
(assert
 (= (+ a b) (+ c d)))
(assert
 (= (+ (* a x) (* b y)) (+ (* c x) (* d y))))
(assert
 (and (distinct a c) true))
(check-sat)
