; benchmark generated from python API
(set-info :status unknown)
(declare-fun l () Real)
(declare-fun k () Real)
(declare-fun v () Real)
(declare-fun a () Real)
(assert
 (> l 0.0))
(assert
 (>= k 0.0))
(assert
 (>= v 0.0))
(assert
 (<= v 1.0))
(assert
 (let ((?x170 (* v v)))
 (<= ?x170 (* (* 4.0 a) (- 1.0 ?x170)))))
(assert
 (<= (* a l) (* 2.0 k)))
(assert
 (let ((?x458 (* 8.0 k)))
(> (* (* v v) (+ l ?x458)) ?x458)))
(check-sat)
