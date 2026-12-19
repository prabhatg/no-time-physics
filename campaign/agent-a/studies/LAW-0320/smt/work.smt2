; benchmark generated from python API
(set-info :status unknown)
(declare-fun q () Real)
(declare-fun a () Real)
(declare-fun x () Real)
(assert
 (and (distinct (* a (- (^ (+ x q) 2.0) (* x x))) (+ (* (* (* 2.0 a) x) q) (* (* a q) q))) true))
(check-sat)
