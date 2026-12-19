; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun x () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(assert
 (= t 1.0))
(assert
 (= x 0.0))
(assert
 (= a 1.0))
(assert
 (= b 0.0))
(assert
 (= c 2.0))
(assert
 (let ((?x99 (- (- (* t c) (* (* 2.0 x) b)) (* (* 2.0 (- (* t t) (* x x))) a))))
 (= ?x99 0.0)))
(assert
 (= d 0.0))
(assert
 (let ((?x106 (+ (* (* 3.0 (- (* t t) (* x x))) a) (* (* 6.0 x) b))))
(and (distinct d ?x106) true)))
(check-sat)
