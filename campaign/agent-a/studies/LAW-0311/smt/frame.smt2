; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun q () Real)
(declare-fun x () Real)
(declare-fun w () Real)
(assert
 (> a b))
(assert
 (>= b 0.0))
(assert
 (= (* (+ a b) x) q))
(assert
 (let ((?x80 (* q x)))
 (= (* (- a b) w) ?x80)))
(assert
 (let ((?x93 (* q q)))
(and (distinct (* (- (* a a) (* b b)) w) ?x93) true)))
(check-sat)
