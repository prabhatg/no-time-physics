; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (let ((?x89 (* b b)))
 (let ((?x71 (* a a)))
 (let ((?x80 (+ ?x71 ?x89)))
 (= ?x80 1.0)))))
(assert
 (and (distinct (- (* 9.0 (+ (* a a) (* b b))) 1.0) 8.0) true))
(check-sat)
