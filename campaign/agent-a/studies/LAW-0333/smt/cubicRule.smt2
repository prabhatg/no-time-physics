; benchmark generated from python API
(set-info :status unknown)
(declare-fun h () Real)
(declare-fun t () Real)
(declare-fun x () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun d () Real)
(assert
 (= b (+ (* a x) (* t h))))
(assert
 (let ((?x72 (+ (* (* 3.0 (+ (* t t) (* x x))) a) (* (* (* 6.0 t) x) h))))
 (= d ?x72)))
(assert
 (let ((?x106 (+ (* (* 3.0 (- (* t t) (* x x))) a) (* (* 6.0 x) b))))
(and (distinct d ?x106) true)))
(check-sat)
