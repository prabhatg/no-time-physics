; benchmark generated from python API
(set-info :status unknown)
(declare-fun g () Real)
(declare-fun a () Real)
(declare-fun d () Real)
(declare-fun r () Real)
(assert
 (> g 0.0))
(assert
 (let ((?x43 (* a a)))
 (= ?x43 (* (* 2.0 g) g))))
(assert
 (let ((?x47 (* r r)))
 (= ?x47 (+ (* a a) (* d d)))))
(assert
 (let ((?x106 (^ r 4.0)))
(let ((?x89 (^ a 4.0)))
(> ?x89 ?x106))))
(check-sat)
