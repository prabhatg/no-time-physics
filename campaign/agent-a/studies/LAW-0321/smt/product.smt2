; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun q () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (>= p 0.0))
(assert
 (>= q 0.0))
(assert
 (>= a b))
(assert
 (>= x y))
(assert
 (< (+ (* p a) (* q x)) (+ (* p b) (* q y))))
(check-sat)
