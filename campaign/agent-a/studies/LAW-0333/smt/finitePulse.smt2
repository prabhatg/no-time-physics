; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (= (+ (+ a b) c) 0.0))
(assert
 (= (+ b (* 2.0 c)) 0.0))
(assert
 (= (+ b (* 4.0 c)) 0.0))
(assert
 (or (and (distinct a 0.0) true) (and (distinct b 0.0) true) (and (distinct c 0.0) true)))
(check-sat)
