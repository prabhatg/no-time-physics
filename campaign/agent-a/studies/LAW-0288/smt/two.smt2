; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (> t 0.0))
(assert
 (> b 0.0))
(assert
 (> a 0.0))
(assert
 (< a 1.0))
(assert
 (= (* (- 1.0 a) (+ x y)) (+ t b)))
(assert
 (let ((?x29 (* t b)))
 (= (* (* (- 1.0 a) x) y) ?x29)))
(assert
 (and (distinct (* (* b (- t x)) (- y t)) (* (* (* a t) x) y)) true))
(check-sat)
