; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (< a 0.0))
(assert
 (and (distinct b 0.0) true))
(assert
 (let ((?x105 (* (* a y) y)))
(let ((?x112 (+ (+ (* (* a x) x) (* (* (/ b 2.0) x) y)) (* (* (/ b 2.0) y) x))))
(and (distinct (+ (+ (* (* a x) x) (* (* b x) y)) ?x105) (+ ?x112 ?x105)) true))))
(check-sat)
