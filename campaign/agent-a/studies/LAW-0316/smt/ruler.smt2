; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun d () Real)
(assert
 (= d (- (+ a b) (* 2.0 c))))
(assert
 (let ((?x116 (* 2.0 c)))
(and (distinct ?x116 (- (+ a b) d)) true)))
(check-sat)
