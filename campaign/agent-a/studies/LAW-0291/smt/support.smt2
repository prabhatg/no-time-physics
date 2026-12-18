; benchmark generated from python API
(set-info :status unknown)
(declare-fun u () Real)
(declare-fun f () Real)
(declare-fun c () Real)
(declare-fun a () Real)
(declare-fun x () Real)
(declare-fun d () Real)
(declare-fun b () Real)
(declare-fun y () Real)
(declare-fun p () Real)
(assert
 (>= u 0.0))
(assert
 (<= u 1.0))
(assert
 (>= f 0.0))
(assert
 (>= x (+ (* u a) c)))
(assert
 (>= y (+ (* u b) d)))
(assert
 (<= p (+ (+ a b) f)))
(assert
 (let ((?x39 (+ c d)))
 (< (* (- 1.0 u) p) ?x39)))
(assert
 (>= p (+ (+ x y) f)))
(check-sat)
