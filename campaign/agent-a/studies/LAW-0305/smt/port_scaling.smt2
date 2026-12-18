; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun d () Real)
(declare-fun t () Real)
(assert
 (>= k 1.0))
(assert
 (= (* (* 2.0 k) (- 2.0 d)) 3.0))
(assert
 (= (* (* 25.0 k) t) 1.0))
(assert
 (let ((?x98 (* 75.0 t)))
(and (distinct ?x98 (* 2.0 (- 2.0 d))) true)))
(check-sat)
