; benchmark generated from python API
(set-info :status unknown)
(declare-fun g () Real)
(declare-fun d () Real)
(declare-fun r () Real)
(assert
 (> g 0.0))
(assert
 (>= d g))
(assert
 (let ((?x47 (* r r)))
 (= ?x47 (+ (* g g) (* d d)))))
(assert
 (let ((?x47 (* r r)))
(> (* (* 2.0 g) g) ?x47)))
(check-sat)
