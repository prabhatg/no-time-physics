; benchmark generated from python API
(set-info :status unknown)
(declare-fun m () Real)
(declare-fun q () Real)
(declare-fun a () Real)
(assert
 (let ((?x893 (* 2.0 m)))
 (= (* a (- q (/ 1.0 2.0))) ?x893)))
(assert
 (and (distinct (/ (* a (^ q 2.0)) 2.0) (+ (/ (* a (^ (- q 1.0) 2.0)) 2.0) (* 2.0 m))) true))
(check-sat)
