; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun d () Real)
(declare-fun c () Real)
(assert
 (let ((?x95 (* b b)))
 (let ((?x94 (* a a)))
 (let ((?x96 (+ ?x94 ?x95)))
 (> ?x96 0.0)))))
(assert
 (> (+ (* c c) (* d d)) 0.0))
(assert
 (= (+ (* a c) (* b d)) 0.0))
(assert
 (= (- (* a d) (* b c)) 0.0))
(check-sat)
