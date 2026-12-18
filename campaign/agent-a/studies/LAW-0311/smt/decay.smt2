; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun s () Real)
(declare-fun q () Real)
(declare-fun w () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (> a b))
(assert
 (>= b 0.0))
(assert
 (let ((?x47 (* q s)))
 (= (* (- a b) w) ?x47)))
(assert
 (let ((?x53 (+ (* (- a) (+ (* (- 1.0 w) x) (* w y))) (* (* q s) y))))
(and (distinct (- (* (* (- (- 1.0 w)) a) x) (* (* w b) y)) ?x53) true)))
(check-sat)
