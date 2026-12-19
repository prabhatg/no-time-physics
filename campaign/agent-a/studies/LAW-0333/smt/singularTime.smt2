; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun x () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(assert
 (= t 0.0))
(assert
 (and (distinct x 0.0) true))
(assert
 (let ((?x86 (- (- (* t c) (* (* 2.0 x) b)) (* (* 2.0 (- (* t t) (* x x))) a))))
 (= ?x86 0.0)))
(assert
 (and (distinct b (* x a)) true))
(check-sat)
