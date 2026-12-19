; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun z () Real)
(assert
 (= (+ (+ a b) c) 0.0))
(assert
 (= x y))
(assert
 (= y z))
(assert
 (and (distinct (+ (+ (* a x) (* b y)) (* c z)) 0.0) true))
(check-sat)
