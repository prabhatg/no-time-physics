; benchmark generated from python API
(set-info :status unknown)
(declare-fun w () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun x () Real)
(assert
 (< w 0.0))
(assert
 (and (distinct a b) true))
(assert
 (let ((?x39 (- (+ (* (* x a) a) (* (* w b) b)) (* (* 2.0 a) (+ (* x a) (* w b))))))
(>= (+ ?x39 (* (* a a) (+ x w))) 0.0)))
(check-sat)
