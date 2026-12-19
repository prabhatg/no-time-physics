; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (> a 0.0))
(assert
 (and (distinct b 0.0) true))
(assert
 (= x (- y (* (* a b) b))))
(assert
 (>= x y))
(check-sat)
