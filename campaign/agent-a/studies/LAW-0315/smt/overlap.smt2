; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun c () Real)
(assert
 (= c (- (+ a b) (* 2.0 k))))
(assert
 (let ((?x98 (* 2.0 k)))
(and (distinct ?x98 (- (+ a b) c)) true)))
(check-sat)
