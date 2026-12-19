; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun c () Real)
(declare-fun b () Real)
(declare-fun k () Real)
(declare-fun q () Real)
(assert
 (>= a 0.0))
(assert
 (>= c 0.0))
(assert
 (let ((?x29 (* b b)))
 (let ((?x28 (* a c)))
 (>= ?x28 ?x29))))
(assert
 (<= a (+ 1.0 (* q k))))
(assert
 (>= b (- 1.0 (* q k))))
(assert
 (let ((?x45 (* q k)))
 (<= c ?x45)))
(assert
 (< (* (* 3.0 q) k) 1.0))
(check-sat)
