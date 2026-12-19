; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun x () Real)
(assert
 (let ((?x33 (* 2.0 d)))
 (let ((?x69 (- 1.0 x)))
 (>= ?x69 ?x33))))
(assert
 (let ((?x69 (- 1.0 x)))
 (>= ?x69 (* (- 2.0) d))))
(assert
 (= x 1.0))
(assert
 (and (distinct d 0.0) true))
(check-sat)
