; benchmark generated from python API
(set-info :status unknown)
(declare-fun g () Real)
(declare-fun d () Real)
(declare-fun r () Real)
(assert
 (= g 1.0))
(assert
 (= d 4.0))
(assert
 (let ((?x47 (* r r)))
 (= ?x47 (+ (* (* 2.0 g) g) (* d d)))))
(assert
 (let ((?x106 (^ r 4.0)))
(let ((?x109 (* 2.0 ?x106)))
(let ((?x65 (* 400.0 (^ g 4.0))))
(< ?x65 ?x109)))))
(check-sat)
