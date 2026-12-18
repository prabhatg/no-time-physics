; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun d () Real)
(declare-fun b () Real)
(assert
 (let ((?x75 (+ (+ (* b b) d) (* (* (* 2.0 (- 1.0 (* x x))) y) y))))
 (<= ?x75 0.0)))
(assert
 (> d (* (* (* 2.0 (- (* x x) 1.0)) y) y)))
(check-sat)
