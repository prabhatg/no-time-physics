; benchmark generated from python API
(set-info :status unknown)
(declare-fun h () Real)
(declare-fun t () Real)
(declare-fun x () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(assert
 (= b (+ (* a x) (* t h))))
(assert
 (= c (+ (* (* 2.0 t) a) (* (* 2.0 x) h))))
(assert
 (let ((?x46 (- (- (* t c) (* (* 2.0 x) b)) (* (* 2.0 (- (* t t) (* x x))) a))))
(and (distinct ?x46 0.0) true)))
(check-sat)
