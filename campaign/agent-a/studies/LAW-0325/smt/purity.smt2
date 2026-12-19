; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun p () Real)
(declare-fun r () Real)
(declare-fun c () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (= x 0.0))
(assert
 (= y 1.0))
(assert
 (= p 1.0))
(assert
 (= r 0.0))
(assert
 (= c (- 1.0 x)))
(assert
 (= a (* p y)))
(assert
 (= b (* r y)))
(assert
 (and (distinct a b) true))
(check-sat)
