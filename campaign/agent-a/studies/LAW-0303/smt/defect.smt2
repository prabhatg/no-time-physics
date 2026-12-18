; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (<= (* x a) (* y b)))
(assert
 (<= (* d b) (+ c (* y a))))
(assert
 (let ((?x79 (* y y)))
 (let ((?x38 (* x d)))
 (> ?x38 ?x79))))
(assert
 (> (* b (- (* x d) (* y y))) (* x c)))
(check-sat)
