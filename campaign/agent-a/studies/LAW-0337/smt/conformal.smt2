; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun a () Real)
(assert
 (= a c))
(assert
 (let ((?x32 (* 4.0 a)))
(and (distinct (* 2.0 (+ a c)) ?x32) true)))
(check-sat)
