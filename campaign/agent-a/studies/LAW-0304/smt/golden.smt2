; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun d () Real)
(assert
 (> p 1.0))
(assert
 (let ((?x29 (* p p)))
 (= ?x29 (+ p 1.0))))
(assert
 (= (* d (+ (* p p) 1.0)) p))
(assert
 (and (distinct (* (* 5.0 d) d) 1.0) true))
(check-sat)
