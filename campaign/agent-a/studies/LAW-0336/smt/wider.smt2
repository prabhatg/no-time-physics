; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (= (+ a b) 1.0))
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (let ((?x58 (+ (* a a) (* b b))))
(< ?x58 1.0)))
(check-sat)
