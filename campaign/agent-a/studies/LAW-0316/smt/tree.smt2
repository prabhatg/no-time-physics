; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun p () Real)
(declare-fun q () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (= (* a p) 1.0))
(assert
 (= (* b q) 1.0))
(assert
 (let ((?x749 (+ a b)))
(and (distinct (* (* a b) (+ p q)) ?x749) true)))
(check-sat)
