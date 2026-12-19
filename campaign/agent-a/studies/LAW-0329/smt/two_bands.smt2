; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun a () Real)
(declare-fun x () Real)
(declare-fun b () Real)
(assert
 (= (^ (- a x) 2.0) (^ (- a y) 2.0)))
(assert
 (= (^ (- b x) 2.0) (^ (- b y) 2.0)))
(assert
 (and (distinct a b) true))
(assert
 (and (distinct x y) true))
(check-sat)
