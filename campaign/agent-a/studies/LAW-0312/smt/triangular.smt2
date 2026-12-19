; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(declare-fun x () Real)
(assert
 (let ((?x99 (^ d 3.0)))
(let ((?x81 (- (* d (- (* d d) (* 0.0 z))) (* 0.0 (- (* x d) (* 0.0 y))))))
(and (distinct (+ ?x81 (* 0.0 (- (* x z) (* d y)))) ?x99) true))))
(check-sat)
