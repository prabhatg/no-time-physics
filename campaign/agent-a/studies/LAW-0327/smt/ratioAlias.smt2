; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun s () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (> r 0.0))
(assert
 (let ((?x233 (* 2.0 r)))
 (= s ?x233)))
(assert
 (= (* r x) (* s y)))
(assert
 (= x 1.0))
(assert
 (and (distinct y x) true))
(check-sat)
