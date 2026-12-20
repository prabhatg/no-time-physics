; benchmark generated from python API
(set-info :status unknown)
(declare-fun u () Real)
(declare-fun v () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun d () Real)
(declare-fun c () Real)
(assert
 (>= u 0.0))
(assert
 (>= v 0.0))
(assert
 (<= u (* (* 2.0 a) b)))
(assert
 (<= v (* (* 2.0 c) d)))
(assert
 (let ((?x83 (* (* 4.0 (+ (* a a) (* c c))) (+ (* b b) (* d d)))))
(> (^ (+ u v) 2.0) ?x83)))
(check-sat)
