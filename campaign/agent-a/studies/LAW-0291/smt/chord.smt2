; benchmark generated from python API
(set-info :status unknown)
(declare-fun s () Real)
(declare-fun d () Real)
(assert
 (>= s 0.0))
(assert
 (<= s 1.0))
(assert
 (>= d 0.0))
(assert
 (< d 1.0))
(assert
 (let ((?x143 (- 1.0 d)))
(> ?x143 (* (+ ?x143 (* d s)) (- 1.0 (* d s))))))
(check-sat)
