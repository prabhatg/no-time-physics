; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun c () Real)
(assert
 (= (+ a b) 0.0))
(assert
 (= (+ a c) 0.0))
(assert
 (let ((?x22 (+ b c)))
 (and (distinct ?x22 0.0) true)))
(assert
 (= a 1.0))
(check-sat)
