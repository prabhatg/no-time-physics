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
 (= (+ b c) 0.0))
(assert
 (or (and (distinct a 0.0) true) (and (distinct b 0.0) true) (and (distinct c 0.0) true)))
(check-sat)
