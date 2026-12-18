; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun q () Real)
(declare-fun c () Real)
(assert
 (> a 0.0))
(assert
 (= q (- (* a x) y)))
(assert
 (let ((?x52 (* q q)))
(let ((?x111 (* 2.0 a)))
(let ((?x36 (- (* ?x111 (- (+ (* q x) c) (/ (* (* a x) x) 2.0))) ?x52)))
(and (distinct ?x36 (- (* ?x111 c) (* y y))) true)))))
(check-sat)
