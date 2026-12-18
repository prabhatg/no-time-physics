; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(declare-fun r () Real)
(declare-fun b () Real)
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (let ((?x86 (* x r)))
 (< ?x86 (* (+ x y) a))))
(assert
 (let ((?x57 (* y r)))
 (<= ?x57 (* (+ x y) b))))
(assert
 (>= r (+ a b)))
(check-sat)
