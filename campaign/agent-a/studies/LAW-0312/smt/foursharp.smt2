; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (>= x 0.0))
(assert
 (<= x 1.0))
(assert
 (let ((?x35 (^ x 3.0)))
 (let ((?x95 (* y y)))
 (<= ?x95 ?x35))))
(assert
 (= (* 6.0 x) 1.0))
(assert
 (let ((?x97 (^ x 4.0)))
(let ((?x99 (* 258.0 ?x97)))
(let ((?x35 (^ x 3.0)))
(let ((?x166 (* 259.0 ?x35)))
(let ((?x53 (- ?x166 ?x99)))
(= ?x53 1.0)))))))
(check-sat)
