; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (>= a (- b)))
(assert
 (>= x y))
(assert
 (< b y))
(assert
 (= (+ a x) 0.0))
(check-sat)
