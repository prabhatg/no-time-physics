; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun r () Real)
(declare-fun x () Real)
(assert
 (= (+ (+ a b) c) 0.0))
(assert
 (= x (+ (+ (+ r a) b) c)))
(assert
 (and (distinct x r) true))
(check-sat)
