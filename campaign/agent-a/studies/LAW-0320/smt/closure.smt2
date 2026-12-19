; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun q () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun p () Real)
(assert
 (and (distinct x y) true))
(assert
 (and (distinct q 0.0) true))
(assert
 (= a b))
(assert
 (= (+ a (* (* q x) p)) (+ b (* (* q p) y))))
(assert
 (and (distinct p 0.0) true))
(check-sat)
